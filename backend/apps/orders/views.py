from rest_framework import viewsets, generics, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import permissions
from django.db.models import Sum, Count
from .models import Order, OrderItem, Cart, CartItem
from .serializers import (
    OrderSerializer, OrderCreateSerializer, OrderStatusUpdateSerializer,
    CartSerializer, CartItemSerializer, AddToCartSerializer, UpdateCartItemSerializer
)
from config.permissions import IsAdmin, IsOrderParticipant
from apps.products.models import Product


class CartViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]

    def list(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        serializer = CartSerializer(cart, context={'request': request})
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def add(self, request):
        serializer = AddToCartSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        cart, _ = Cart.objects.get_or_create(user=request.user)
        product = Product.objects.get(id=serializer.validated_data['product_id'])
        variant_id = serializer.validated_data.get('variant_id')
        quantity = serializer.validated_data['quantity']

        filter_kwargs = {'cart': cart, 'product': product}
        if variant_id:
            filter_kwargs['variant_id'] = variant_id
        else:
            filter_kwargs['variant__isnull'] = True

        cart_item, created = CartItem.objects.get_or_create(
            **filter_kwargs,
            defaults={'quantity': quantity}
        )
        if not created:
            cart_item.quantity += quantity
            cart_item.save()

        return Response(CartSerializer(cart, context={'request': request}).data)

    @action(detail=False, methods=['put'])
    def update_item(self, request):
        item_id = request.data.get('item_id')
        serializer = UpdateCartItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            cart_item = CartItem.objects.get(id=item_id, cart__user=request.user)
            cart_item.quantity = serializer.validated_data['quantity']
            cart_item.save()
            cart = Cart.objects.get(user=request.user)
            return Response(CartSerializer(cart, context={'request': request}).data)
        except CartItem.DoesNotExist:
            return Response({'error': 'Item no encontrado.'}, status=404)

    @action(detail=False, methods=['delete'])
    def remove(self, request):
        item_id = request.data.get('item_id')
        try:
            cart_item = CartItem.objects.get(id=item_id, cart__user=request.user)
            cart_item.delete()
            cart = Cart.objects.get(user=request.user)
            return Response(CartSerializer(cart, context={'request': request}).data)
        except CartItem.DoesNotExist:
            return Response({'error': 'Item no encontrado.'}, status=404)

    @action(detail=False, methods=['delete'])
    def clear(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        cart.items.all().delete()
        return Response(CartSerializer(cart, context={'request': request}).data)


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Order.objects.all()
        if user.is_vendor:
            return Order.objects.filter(items__vendor=user).distinct()
        return Order.objects.filter(buyer=user)

    def get_permissions(self):
        if self.action == 'create':
            return [permissions.IsAuthenticated()]
        if self.action in ['update', 'partial_update']:
            return [permissions.IsAuthenticated(), IsAdmin()]
        return [permissions.IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        serializer = OrderCreateSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)

        cart = Cart.objects.filter(user=request.user).first()
        if not cart or not cart.items.exists():
            return Response({'error': 'Carrito vacío.'}, status=400)

        from django.db.models import F

        cart_items = cart.items.select_related('product', 'variant').all()

        for cart_item in cart_items:
            product = cart_item.product
            if product.stock < cart_item.quantity:
                return Response({
                    'error': f'Stock insuficiente para {product.name}. Disponible: {product.stock}'
                }, status=400)

        subtotal = cart.total
        shipping_cost = 0
        total = subtotal + shipping_cost

        order = Order.objects.create(
            buyer=request.user,
            subtotal=subtotal,
            shipping_cost=shipping_cost,
            total=total,
            shipping_address=serializer.validated_data['shipping_address'],
            shipping_city=serializer.validated_data['shipping_city'],
            shipping_department=serializer.validated_data['shipping_department'],
            notes=serializer.validated_data.get('notes', ''),
        )

        for cart_item in cart_items:
            product_image = ''
            primary_image = cart_item.product.images.filter(is_primary=True).first()
            if primary_image:
                product_image = primary_image.image.url

            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                variant=cart_item.variant,
                vendor=cart_item.product.vendor,
                quantity=cart_item.quantity,
                unit_price=cart_item.unit_price,
                product_name=cart_item.product.name,
                product_image=product_image,
            )
            Product.objects.filter(pk=cart_item.product.pk).update(
                stock=F('stock') - cart_item.quantity,
                sales_count=F('sales_count') + cart_item.quantity
            )

        cart.items.all().delete()

        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        order = self.get_object()
        serializer = OrderStatusUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        order.status = serializer.validated_data['status']
        if 'tracking_number' in serializer.validated_data:
            order.tracking_number = serializer.validated_data['tracking_number']
        order.save()

        return Response(OrderSerializer(order).data)

    @action(detail=False, methods=['get'])
    def vendor_orders(self, request):
        if not request.user.is_vendor:
            return Response({'error': 'No eres vendedor.'}, status=403)
        orders = Order.objects.filter(items__vendor=request.user).distinct()
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)
