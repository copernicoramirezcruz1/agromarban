from django.db import models
from django.conf import settings
import uuid


class NotificationType(models.TextChoices):
    ORDER = 'order', 'Pedido'
    PAYMENT = 'payment', 'Pago'
    PRODUCT = 'product', 'Producto'
    REVIEW = 'review', 'Reseña'
    CHAT = 'chat', 'Chat'
    SYSTEM = 'system', 'Sistema'
    VENDOR = 'vendor', 'Vendedor'


class Notification(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=20, choices=NotificationType.choices, verbose_name='Tipo')
    title = models.CharField(max_length=255, verbose_name='Título')
    message = models.TextField(verbose_name='Mensaje')
    link = models.CharField(max_length=500, blank=True, verbose_name='Enlace')
    is_read = models.BooleanField(default=False, verbose_name='Leída')
    read_at = models.DateTimeField(null=True, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Notificación'
        verbose_name_plural = 'Notificaciones'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.title} - {self.user.email}'


class EmailNotification(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='email_notifications')
    subject = models.CharField(max_length=255, verbose_name='Asunto')
    body = models.TextField(verbose_name='Cuerpo')
    sent_at = models.DateTimeField(null=True, blank=True)
    is_sent = models.BooleanField(default=False, verbose_name='Enviado')
    error_message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Notificación por email'
        verbose_name_plural = 'Notificaciones por email'
