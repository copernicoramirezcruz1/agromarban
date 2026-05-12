from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model

User = get_user_model()


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created and instance.role == User.Role.VENDOR:
        from apps.vendors.models import VendorProfile
        VendorProfile.objects.get_or_create(
            user=instance,
            defaults={
                'store_name': f'Tienda de {instance.get_full_name()}',
                'store_slug': f'tienda-{instance.username}',
            }
        )
