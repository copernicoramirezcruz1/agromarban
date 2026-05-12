from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Product


@receiver(post_save, sender=Product)
def update_vendor_product_count(sender, instance, **kwargs):
    if hasattr(instance.vendor, 'vendor_profile'):
        profile = instance.vendor.vendor_profile
        profile.total_products = profile.user.products.filter(status='approved').count()
        profile.save(update_fields=['total_products'])
