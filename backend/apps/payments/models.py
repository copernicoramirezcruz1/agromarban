from django.db import models
from django.conf import settings
from apps.orders.models import Order
import uuid


class PaymentMethod(models.TextChoices):
    QR = 'qr', 'Código QR'
    CASH = 'cash', 'Efectivo'
    TRANSFER = 'transfer', 'Transferencia bancaria'


class PaymentStatus(models.TextChoices):
    PENDING = 'pending', 'Pendiente'
    PROCESSING = 'processing', 'Procesando'
    COMPLETED = 'completed', 'Completado'
    FAILED = 'failed', 'Fallido'
    REFUNDED = 'refunded', 'Reembolsado'


class Payment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    payment_number = models.CharField(max_length=20, unique=True, verbose_name='Número de pago')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='payments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='payments')
    method = models.CharField(max_length=20, choices=PaymentMethod.choices, verbose_name='Método de pago')
    status = models.CharField(max_length=20, choices=PaymentStatus.choices, default=PaymentStatus.PENDING, verbose_name='Estado')
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Monto')
    currency = models.CharField(max_length=3, default='BOB', verbose_name='Moneda')
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True, verbose_name='Código QR')
    qr_data = models.TextField(blank=True, verbose_name='Datos QR')
    receipt_image = models.ImageField(upload_to='receipts/', blank=True, null=True, verbose_name='Comprobante')
    transaction_id = models.CharField(max_length=100, blank=True, verbose_name='ID de transacción')
    metadata = models.JSONField(default=dict, blank=True)
    paid_at = models.DateTimeField(null=True, blank=True, verbose_name='Fecha de pago')
    verified_at = models.DateTimeField(null=True, blank=True, verbose_name='Fecha de verificación')
    verified_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='verified_payments')
    notes = models.TextField(blank=True, verbose_name='Notas')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Pago'
        verbose_name_plural = 'Pagos'
        ordering = ['-created_at']

    def __str__(self):
        return f'Pago #{self.payment_number}'

    def save(self, *args, **kwargs):
        if not self.payment_number:
            import random
            import string
            self.payment_number = 'PAY' + ''.join(random.choices(string.digits, k=8))
        super().save(*args, **kwargs)


class PaymentVerification(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    payment = models.ForeignKey(Payment, on_delete=models.CASCADE, related_name='verifications')
    verified_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    is_valid = models.BooleanField(verbose_name='Es válido')
    notes = models.TextField(blank=True, verbose_name='Notas')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Verificación de pago'
        verbose_name_plural = 'Verificaciones de pagos'
