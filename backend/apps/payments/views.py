import qrcode
import io
import base64
from decimal import Decimal
from django.core.files.base import ContentFile
from django.utils import timezone
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import permissions
from .models import Payment, PaymentVerification
from .serializers import (
    PaymentSerializer, PaymentCreateSerializer,
    PaymentVerificationSerializer
)
from config.permissions import IsAdmin
from apps.orders.models import Order


class PaymentViewSet(viewsets.ModelViewSet):
    serializer_class = PaymentSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Payment.objects.all()
        return Payment.objects.filter(user=user)

    @action(detail=False, methods=['post'])
    def create_payment(self, request):
        serializer = PaymentCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            order = Order.objects.get(
                id=serializer.validated_data['order_id'],
                buyer=request.user
            )
        except Order.DoesNotExist:
            return Response({'error': 'Pedido no encontrado.'}, status=404)

        existing_payment = Payment.objects.filter(
            order=order, status__in=['pending', 'processing', 'completed']
        ).first()
        if existing_payment:
            return Response({'error': 'Ya existe un pago para este pedido.'}, status=400)

        payment = Payment.objects.create(
            order=order,
            user=request.user,
            method=serializer.validated_data['method'],
            amount=order.total,
            notes=serializer.validated_data.get('notes', ''),
            transaction_id=serializer.validated_data.get('transaction_id', ''),
        )

        if serializer.validated_data['method'] == 'qr':
            qr = qrcode.QRCode(version=1, box_size=10, border=5)
            qr_data = f"AGROMARKET|{payment.payment_number}|{payment.amount}|BOB"
            qr.add_data(qr_data)
            qr.make(fit=True)
            img = qr.make_image(fill_color="black", back_color="white")

            buffer = io.BytesIO()
            img.save(buffer, format='PNG')
            buffer.seek(0)

            payment.qr_code.save(f'qr_{payment.payment_number}.png', ContentFile(buffer.getvalue()))
            payment.qr_data = qr_data
            payment.save()

        if 'receipt_image' in serializer.validated_data:
            payment.receipt_image = serializer.validated_data['receipt_image']
            payment.status = 'processing'
            payment.save()

        return Response(PaymentSerializer(payment).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def upload_receipt(self, request, pk=None):
        payment = self.get_object()
        receipt = request.FILES.get('receipt_image')
        if not receipt:
            return Response({'error': 'Comprobante requerido.'}, status=400)
        payment.receipt_image = receipt
        payment.status = 'processing'
        payment.save()
        return Response(PaymentSerializer(payment).data)

    @action(detail=True, methods=['post'])
    def verify(self, request, pk=None):
        if not request.user.is_admin:
            return Response({'error': 'No autorizado.'}, status=403)

        payment = self.get_object()
        serializer = PaymentVerificationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        PaymentVerification.objects.create(
            payment=payment,
            verified_by=request.user,
            is_valid=serializer.validated_data['is_valid'],
            notes=serializer.validated_data.get('notes', '')
        )

        if serializer.validated_data['is_valid']:
            payment.status = 'completed'
            payment.paid_at = timezone.now()
            payment.verified_at = timezone.now()
            payment.verified_by = request.user
            payment.order.status = 'confirmed'
            payment.order.save()
        else:
            payment.status = 'failed'

        payment.save()
        return Response(PaymentSerializer(payment).data)

    @action(detail=False, methods=['get'])
    def by_order(self, request):
        order_id = request.query_params.get('order_id')
        if not order_id:
            return Response({'error': 'order_id requerido.'}, status=400)
        payments = Payment.objects.filter(order_id=order_id, user=request.user)
        serializer = PaymentSerializer(payments, many=True)
        return Response(serializer.data)
