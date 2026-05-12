from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import VendorProfile


@receiver(post_save, sender=VendorProfile)
def update_user_role(sender, instance, **kwargs):
    if instance.status == 'approved' and instance.user.role != 'vendor':
        instance.user.role = 'vendor'
        instance.user.save(update_fields=['role'])
