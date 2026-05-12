from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Notification
from apps.orders.models import Order
from apps.payments.models import Payment


@receiver(post_save, sender=Order)
def order_notification(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            user=instance.buyer,
            notification_type='order',
            title='Pedido creado',
            message=f'Tu pedido #{instance.order_number} ha sido creado exitosamente.',
            link=f'/orders/{instance.id}'
        )


@receiver(post_save, sender=Payment)
def payment_notification(sender, instance, created, **kwargs):
    if not created and instance.status == 'completed':
        Notification.objects.create(
            user=instance.user,
            notification_type='payment',
            title='Pago confirmado',
            message=f'Tu pago #{instance.payment_number} ha sido confirmado.',
            link=f'/orders/{instance.order.id}'
        )
