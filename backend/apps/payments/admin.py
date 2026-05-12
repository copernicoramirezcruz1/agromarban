from django.contrib import admin
from .models import Payment, PaymentVerification


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['payment_number', 'order', 'user', 'method', 'status', 'amount', 'created_at']
    list_filter = ['status', 'method', 'created_at']
    search_fields = ['payment_number', 'order__order_number']


@admin.register(PaymentVerification)
class PaymentVerificationAdmin(admin.ModelAdmin):
    list_display = ['payment', 'verified_by', 'is_valid', 'created_at']
