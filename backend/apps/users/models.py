from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
import uuid


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'admin', 'Administrador'
        VENDOR = 'vendor', 'Vendedor'
        BUYER = 'buyer', 'Comprador'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True, verbose_name='Correo electrónico')
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.BUYER, verbose_name='Rol')
    phone = models.CharField(max_length=20, blank=True, verbose_name='Teléfono')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='Avatar')
    document_type = models.CharField(max_length=20, blank=True, verbose_name='Tipo de documento')
    document_number = models.CharField(max_length=30, blank=True, verbose_name='Número de documento')
    address = models.TextField(blank=True, verbose_name='Dirección')
    city = models.CharField(max_length=100, blank=True, verbose_name='Ciudad')
    department = models.CharField(max_length=100, blank=True, verbose_name='Departamento')
    latitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    longitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    is_verified = models.BooleanField(default=False, verbose_name='Verificado')
    is_blocked = models.BooleanField(default=False, verbose_name='Bloqueado')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.get_full_name()} ({self.email})'

    @property
    def is_admin(self):
        return self.role == self.Role.ADMIN

    @property
    def is_vendor(self):
        return self.role == self.Role.VENDOR

    @property
    def is_buyer(self):
        return self.role == self.Role.BUYER


class UserActivity(models.Model):
    class Action(models.TextChoices):
        LOGIN = 'login', 'Inicio de sesión'
        LOGOUT = 'logout', 'Cierre de sesión'
        PURCHASE = 'purchase', 'Compra'
        REVIEW = 'review', 'Reseña'
        PROFILE_UPDATE = 'profile_update', 'Actualización de perfil'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities')
    action = models.CharField(max_length=20, choices=Action.choices)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Actividad de usuario'
        verbose_name_plural = 'Actividades de usuarios'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.email} - {self.get_action_display()}'
