from rest_framework import serializers
from .models import Order, OrderItem, Cart, CartItem, OrderStatus
from apps.products.serializers import ProductListSerializer


class OrderItemSerializer(serializers.ModelSerializer):
    product_detail = ProductListSerializer(source='product', read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_detail', 'variant', 'quantity',
                  'unit_price', 'total_price', 'product_name', 'product_image']
        read_only_fields = ['id', 'total_price', 'product_name', 'product_image']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    buyer_name = serializers.SerializerMethodField()
    items_count = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ['id', 'order_number', 'buyer', 'buyer_name', 'status',
                  'subtotal', 'shipping_cost', 'tax', 'discount', 'total',
                  'shipping_address', 'shipping_city', 'shipping_department',
                  'notes', 'tracking_number', 'items', 'items_count',
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'order_number', 'buyer', 'created_at', 'updated_at']

    def get_buyer_name(self, obj):
        return obj.buyer.get_full_name()

    def get_items_count(self, obj):
        return obj.items.count()


class OrderCreateSerializer(serializers.Serializer):
    shipping_address = serializers.CharField()
    shipping_city = serializers.CharField(max_length=100)
    shipping_department = serializers.CharField(max_length=100)
    notes = serializers.CharField(required=False, allow_blank=True)

    def validate(self, attrs):
        user = self.context['request'].user
        cart = Cart.objects.filter(user=user).first()
        if not cart or not cart.items.exists():
            raise serializers.ValidationError('El carrito está vacío.')
        return attrs


class OrderStatusUpdateSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=OrderStatus.choices)
    tracking_number = serializers.CharField(required=False, allow_blank=True)

    def validate_status(self, value):
        valid_statuses = ['confirmed', 'processing', 'shipped', 'delivered', 'cancelled']
        if value not in valid_statuses:
            raise serializers.ValidationError(f'Estado no válido. Use: {", ".join(valid_statuses)}')
        return value


class CartItemSerializer(serializers.ModelSerializer):
    product_detail = ProductListSerializer(source='product', read_only=True)
    unit_price = serializers.ReadOnlyField()
    total_price = serializers.ReadOnlyField()

    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_detail', 'variant', 'quantity',
                  'unit_price', 'total_price', 'created_at']
        read_only_fields = ['id', 'created_at']


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    total = serializers.ReadOnlyField()
    items_count = serializers.ReadOnlyField()

    class Meta:
        model = Cart
        fields = ['id', 'items', 'total', 'items_count', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class AddToCartSerializer(serializers.Serializer):
    product_id = serializers.UUIDField()
    variant_id = serializers.UUIDField(required=False)
    quantity = serializers.IntegerField(min_value=1, default=1)

    def validate_product_id(self, value):
        from apps.products.models import Product
        try:
            product = Product.objects.get(id=value, status='approved', is_active=True)
            if not product.is_in_stock:
                raise serializers.ValidationError('Producto sin stock.')
            return value
        except Product.DoesNotExist:
            raise serializers.ValidationError('Producto no encontrado.')


class UpdateCartItemSerializer(serializers.Serializer):
    quantity = serializers.IntegerField(min_value=1)
