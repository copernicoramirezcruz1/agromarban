from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import permissions
from .models import Review, ReviewImage, ReviewHelpful
from .serializers import ReviewSerializer, ReviewCreateSerializer
from apps.products.models import Product
from apps.orders.models import Order


class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        product_id = self.request.query_params.get('product_id')
        if product_id:
            return Review.objects.filter(product_id=product_id, is_approved=True)
        return Review.objects.filter(user=self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = ReviewCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            product = Product.objects.get(id=serializer.validated_data['product_id'])
        except Product.DoesNotExist:
            return Response({'error': 'Producto no encontrado.'}, status=404)

        existing = Review.objects.filter(product=product, user=request.user).first()
        if existing:
            return Response({'error': 'Ya has reseñado este producto.'}, status=400)

        is_verified = Order.objects.filter(
            buyer=request.user,
            items__product=product,
            status='delivered'
        ).exists()

        review = Review.objects.create(
            product=product,
            user=request.user,
            rating=serializer.validated_data['rating'],
            title=serializer.validated_data.get('title', ''),
            comment=serializer.validated_data['comment'],
            is_verified_purchase=is_verified,
        )

        images = serializer.validated_data.get('images', [])
        for image in images:
            ReviewImage.objects.create(review=review, image=image)

        return Response(ReviewSerializer(review, context={'request': request}).data, status=201)

    @action(detail=True, methods=['post'])
    def helpful(self, request, pk=None):
        review = self.get_object()
        vote, created = ReviewHelpful.objects.get_or_create(review=review, user=request.user)
        if not created:
            vote.delete()
            return Response({'status': 'removed'})
        review.helpful_count += 1
        review.save()
        return Response({'status': 'added'})
