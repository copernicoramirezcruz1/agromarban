from django.contrib import admin
from .models import VendorProfile, VendorDocument


class VendorDocumentInline(admin.TabularInline):
    model = VendorDocument
    extra = 0


@admin.register(VendorProfile)
class VendorProfileAdmin(admin.ModelAdmin):
    list_display = ['store_name', 'user', 'status', 'rating_average', 'total_sales', 'created_at']
    list_filter = ['status', 'is_featured']
    search_fields = ['store_name', 'user__email']
    inlines = [VendorDocumentInline]
