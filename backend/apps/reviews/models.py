from django.db import models
from django.conf import settings
from apps.products.models import Product
from apps.orders.models import Order
import uuid


class Review(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reviews')
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True, blank=True, related_name='reviews')
    rating = models.PositiveSmallIntegerField(verbose_name='Calificación', help_text='1-5 estrellas')
    title = models.CharField(max_length=200, blank=True, verbose_name='Título')
    comment = models.TextField(verbose_name='Comentario')
    is_verified_purchase = models.BooleanField(default=False, verbose_name='Compra verificada')
    is_approved = models.BooleanField(default=True, verbose_name='Aprobado')
    helpful_count = models.PositiveIntegerField(default=0, verbose_name='Votos útiles')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Reseña'
        verbose_name_plural = 'Reseñas'
        unique_together = ['product', 'user', 'order']
        ordering = ['-created_at']

    def __str__(self):
        return f'Reseña de {self.user.email} para {self.product.name}'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.product.rating_average = self.product.reviews.filter(is_approved=True).aggregate(
            avg=models.Avg('rating')
        )['avg'] or 0
        self.product.rating_count = self.product.reviews.filter(is_approved=True).count()
        self.product.save(update_fields=['rating_average', 'rating_count'])


class ReviewImage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='reviews/', verbose_name='Imagen')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Imagen de reseña'
        verbose_name_plural = 'Imágenes de reseñas'


class ReviewHelpful(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='helpful_votes')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['review', 'user']
