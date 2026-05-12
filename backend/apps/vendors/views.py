from rest_framework import viewsets, generics, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import permissions
from django.utils import timezone
from .models import VendorProfile, VendorDocument
from .serializers import (
    VendorProfileSerializer, VendorCreateSerializer,
    VendorApprovalSerializer, VendorListSerializer
)
from config.permissions import IsAdmin


class VendorViewSet(viewsets.ModelViewSet):
    serializer_class = VendorProfileSerializer

    def get_queryset(self):
        if self.request.user.is_admin:
            return VendorProfile.objects.all()
        return VendorProfile.objects.filter(status='approved')

    def get_serializer_class(self):
        if self.action == 'list':
            return VendorListSerializer
        return VendorProfileSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    @action(detail=False, methods=['post'])
    def register(self, request):
        serializer = VendorCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        if hasattr(request.user, 'vendor_profile'):
            return Response({'error': 'Ya tienes un perfil de vendedor.'}, status=400)

        from django.utils.text import slugify
        import uuid
        store_slug = slugify(serializer.validated_data['store_name'])
        if VendorProfile.objects.filter(store_slug=store_slug).exists():
            store_slug = f"{store_slug}-{str(uuid.uuid4())[:8]}"

        vendor = VendorProfile.objects.create(
            user=request.user,
            store_slug=store_slug,
            **serializer.validated_data
        )

        request.user.role = 'vendor'
        request.user.save()

        return Response(
            VendorProfileSerializer(vendor).data,
            status=201
        )

    @action(detail=False, methods=['get'])
    def my_profile(self, request):
        if not hasattr(request.user, 'vendor_profile'):
            return Response({'error': 'No eres vendedor.'}, status=404)
        serializer = VendorProfileSerializer(request.user.vendor_profile)
        return Response(serializer.data)

    @action(detail=False, methods=['put'])
    def update_profile(self, request):
        if not hasattr(request.user, 'vendor_profile'):
            return Response({'error': 'No eres vendedor.'}, status=404)
        vendor = request.user.vendor_profile
        serializer = VendorCreateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        for attr, value in serializer.validated_data.items():
            setattr(vendor, attr, value)
        vendor.save()
        return Response(VendorProfileSerializer(vendor).data)

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        if not request.user.is_admin:
            return Response({'error': 'No autorizado.'}, status=403)
        vendor = self.get_object()
        vendor.status = 'approved'
        vendor.approved_at = timezone.now()
        vendor.rejection_reason = ''
        vendor.save()
        return Response({'success': True, 'message': 'Vendedor aprobado.'})

    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        if not request.user.is_admin:
            return Response({'error': 'No autorizado.'}, status=403)
        vendor = self.get_object()
        serializer = VendorApprovalSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        vendor.status = 'rejected'
        vendor.rejection_reason = serializer.validated_data.get('rejection_reason', '')
        vendor.save()
        return Response({'success': True, 'message': 'Vendedor rechazado.'})

    @action(detail=False, methods=['get'])
    def pending(self, request):
        if not request.user.is_admin:
            return Response({'error': 'No autorizado.'}, status=403)
        vendors = VendorProfile.objects.filter(status='pending')
        serializer = VendorListSerializer(vendors, many=True)
        return Response(serializer.data)
