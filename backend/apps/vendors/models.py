from django.db import models
from django.conf import settings
import uuid


class VendorStatus(models.TextChoices):
    PENDING = 'pending', 'Pendiente de aprobación'
    APPROVED = 'approved', 'Aprobado'
    REJECTED = 'rejected', 'Rechazado'
    SUSPENDED = 'suspended', 'Suspendido'


class VendorProfile(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='vendor_profile')
    store_name = models.CharField(max_length=200, verbose_name='Nombre de tienda')
    store_slug = models.SlugField(unique=True, verbose_name='Slug de tienda')
    description = models.TextField(blank=True, verbose_name='Descripción')
    logo = models.ImageField(upload_to='vendors/logos/', blank=True, null=True, verbose_name='Logo')
    banner = models.ImageField(upload_to='vendors/banners/', blank=True, null=True, verbose_name='Banner')
    status = models.CharField(max_length=20, choices=VendorStatus.choices, default=VendorStatus.PENDING, verbose_name='Estado')
    is_featured = models.BooleanField(default=False, verbose_name='Destacado')
    rating_average = models.DecimalField(max_digits=3, decimal_places=2, default=0, verbose_name='Rating promedio')
    total_sales = models.PositiveIntegerField(default=0, verbose_name='Total de ventas')
    total_products = models.PositiveIntegerField(default=0, verbose_name='Total de productos')
    commission_rate = models.DecimalField(max_digits=5, decimal_places=2, default=5.00, verbose_name='Tasa de comisión (%)')
    business_name = models.CharField(max_length=200, blank=True, verbose_name='Razón social')
    tax_id = models.CharField(max_length=50, blank=True, verbose_name='NIT/CI')
    bank_name = models.CharField(max_length=100, blank=True, verbose_name='Banco')
    bank_account = models.CharField(max_length=50, blank=True, verbose_name='Número de cuenta')
    address = models.TextField(blank=True, verbose_name='Dirección')
    city = models.CharField(max_length=100, blank=True, verbose_name='Ciudad')
    department = models.CharField(max_length=100, blank=True, verbose_name='Departamento')
    latitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    longitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    phone = models.CharField(max_length=20, blank=True, verbose_name='Teléfono')
    whatsapp = models.CharField(max_length=20, blank=True, verbose_name='WhatsApp')
    rejection_reason = models.TextField(blank=True, verbose_name='Razón de rechazo')
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    approved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = 'Perfil de vendedor'
        verbose_name_plural = 'Perfiles de vendedores'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.store_name} ({self.user.email})'

    @property
    def is_approved(self):
        return self.status == VendorStatus.APPROVED


class VendorDocument(models.Model):
    class DocumentType(models.TextChoices):
        ID = 'id', 'Documento de identidad'
        TAX = 'tax', 'Documento tributario'
        LICENSE = 'license', 'Licencia'
        OTHER = 'other', 'Otro'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    vendor = models.ForeignKey(VendorProfile, on_delete=models.CASCADE, related_name='documents')
    document_type = models.CharField(max_length=20, choices=DocumentType.choices, verbose_name='Tipo de documento')
    file = models.FileField(upload_to='vendors/documents/', verbose_name='Archivo')
    description = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Documento de vendedor'
        verbose_name_plural = 'Documentos de vendedores'
