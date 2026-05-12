from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Order


@receiver(post_save, sender=Order)
def update_vendor_sales(sender, instance, **kwargs):
    if instance.status == 'delivered':
        for item in instance.items.all():
            if item.vendor and hasattr(item.vendor, 'vendor_profile'):
                profile = item.vendor.vendor_profile
                from django.db.models import Sum
                total = profile.user.order_items_as_vendor.filter(
                    order__status='delivered'
                ).aggregate(total=Sum('total_price'))['total'] or 0
                profile.total_sales = total
                profile.save(update_fields=['total_sales'])
