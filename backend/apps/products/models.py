from django.db import models
from django.conf import settings
import uuid


class Category(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True, verbose_name='Nombre')
    slug = models.SlugField(unique=True, verbose_name='Slug')
    description = models.TextField(blank=True, verbose_name='Descripción')
    icon = models.CharField(max_length=50, blank=True, verbose_name='Icono')
    image = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name='Imagen')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children', verbose_name='Categoría padre')
    is_active = models.BooleanField(default=True, verbose_name='Activo')
    order = models.IntegerField(default=0, verbose_name='Orden')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    @property
    def full_path(self):
        path = [self.name]
        parent = self.parent
        while parent:
            path.insert(0, parent.name)
            parent = parent.parent
        return ' > '.join(path)


class ProductType(models.TextChoices):
    LIVESTOCK = 'livestock', 'Pecuario'
    AGRICULTURE = 'agriculture', 'Agrícola'


class ProductStatus(models.TextChoices):
    DRAFT = 'draft', 'Borrador'
    PENDING = 'pending', 'Pendiente de aprobación'
    APPROVED = 'approved', 'Aprobado'
    REJECTED = 'rejected', 'Rechazado'
    INACTIVE = 'inactive', 'Inactivo'


class Product(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    vendor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='products')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='products')
    name = models.CharField(max_length=255, verbose_name='Nombre')
    slug = models.SlugField(unique=True, verbose_name='Slug')
    description = models.TextField(verbose_name='Descripción')
    short_description = models.CharField(max_length=500, blank=True, verbose_name='Descripción corta')
    product_type = models.CharField(max_length=20, choices=ProductType.choices, verbose_name='Tipo de producto')
    status = models.CharField(max_length=20, choices=ProductStatus.choices, default=ProductStatus.DRAFT, verbose_name='Estado')
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Precio')
    compare_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, verbose_name='Precio comparación')
    cost_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, verbose_name='Precio de costo')
    sku = models.CharField(max_length=50, null=True, blank=True, verbose_name='SKU')
    stock = models.PositiveIntegerField(default=0, verbose_name='Stock')
    min_stock = models.PositiveIntegerField(default=1, verbose_name='Stock mínimo')
    unit = models.CharField(max_length=20, default='unidad', verbose_name='Unidad')
    weight = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, verbose_name='Peso (kg)')
    is_featured = models.BooleanField(default=False, verbose_name='Destacado')
    is_active = models.BooleanField(default=True, verbose_name='Activo')
    views_count = models.PositiveIntegerField(default=0, verbose_name='Visualizaciones')
    sales_count = models.PositiveIntegerField(default=0, verbose_name='Ventas')
    rating_average = models.DecimalField(max_digits=3, decimal_places=2, default=0, verbose_name='Rating promedio')
    rating_count = models.PositiveIntegerField(default=0, verbose_name='Cantidad de ratings')
    rejection_reason = models.TextField(blank=True, verbose_name='Razón de rechazo')
    tags = models.JSONField(default=list, blank=True, verbose_name='Etiquetas')
    attributes = models.JSONField(default=list, blank=True, verbose_name='Atributos', help_text='Lista de objetos {name, value}')
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            import uuid
            base_slug = slugify(self.name)
            if not base_slug:
                base_slug = str(uuid.uuid4())[:8]
            slug = base_slug
            counter = 1
            while Product.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    @property
    def is_in_stock(self):
        return self.stock > 0

    @property
    def discount_percentage(self):
        if self.compare_price and self.compare_price > self.price:
            return round(((self.compare_price - self.price) / self.compare_price) * 100)
        return 0


class ProductImage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/', verbose_name='Imagen')
    alt_text = models.CharField(max_length=255, blank=True, verbose_name='Texto alternativo')
    is_primary = models.BooleanField(default=False, verbose_name='Imagen principal')
    order = models.IntegerField(default=0, verbose_name='Orden')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Imagen de producto'
        verbose_name_plural = 'Imágenes de productos'
        ordering = ['order']

    def __str__(self):
        return f'Imagen de {self.product.name}'


class ProductVariant(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variants')
    name = models.CharField(max_length=100, verbose_name='Nombre variante')
    sku = models.CharField(max_length=50, unique=True, blank=True, verbose_name='SKU')
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Precio')
    stock = models.PositiveIntegerField(default=0, verbose_name='Stock')
    attributes = models.JSONField(default=dict, blank=True, verbose_name='Atributos')
    is_active = models.BooleanField(default=True, verbose_name='Activo')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Variante de producto'
        verbose_name_plural = 'Variantes de productos'

    def __str__(self):
        return f'{self.product.name} - {self.name}'


class Wishlist(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='wishlist')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='wishlisted_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Favorito'
        verbose_name_plural = 'Favoritos'
        unique_together = ['user', 'product']
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.email} - {self.product.name}'
