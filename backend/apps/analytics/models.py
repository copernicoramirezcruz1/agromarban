from django.db import models
import uuid


class AnalyticsEvent(models.Model):
    class EventType(models.TextChoices):
        PAGE_VIEW = 'page_view', 'Vista de página'
        PRODUCT_VIEW = 'product_view', 'Vista de producto'
        ADD_TO_CART = 'add_to_cart', 'Agregar al carrito'
        PURCHASE = 'purchase', 'Compra'
        SEARCH = 'search', 'Búsqueda'
        LOGIN = 'login', 'Inicio de sesión'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    event_type = models.CharField(max_length=20, choices=EventType.choices)
    user_id = models.UUIDField(null=True, blank=True)
    session_id = models.CharField(max_length=100, blank=True)
    data = models.JSONField(default=dict, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Evento de analítica'
        verbose_name_plural = 'Eventos de analítica'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['event_type', 'created_at']),
            models.Index(fields=['user_id']),
        ]


class DailyStats(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    date = models.DateField(unique=True)
    total_orders = models.PositiveIntegerField(default=0)
    total_revenue = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    total_users = models.PositiveIntegerField(default=0)
    new_users = models.PositiveIntegerField(default=0)
    total_products = models.PositiveIntegerField(default=0)
    page_views = models.PositiveIntegerField(default=0)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Estadística diaria'
        verbose_name_plural = 'Estadísticas diarias'
        ordering = ['-date']
