from rest_framework import serializers
from .models import Payment, PaymentVerification, PaymentMethod


class PaymentSerializer(serializers.ModelSerializer):
    order_number = serializers.SerializerMethodField()

    class Meta:
        model = Payment
        fields = ['id', 'payment_number', 'order', 'order_number', 'method',
                  'status', 'amount', 'currency', 'qr_code', 'receipt_image',
                  'transaction_id', 'paid_at', 'verified_at', 'notes',
                  'created_at']
        read_only_fields = ['id', 'payment_number', 'qr_code', 'qr_data',
                           'verified_at', 'verified_by', 'created_at']

    def get_order_number(self, obj):
        return obj.order.order_number


class PaymentCreateSerializer(serializers.Serializer):
    order_id = serializers.UUIDField()
    method = serializers.ChoiceField(choices=PaymentMethod.choices)
    receipt_image = serializers.ImageField(required=False)
    transaction_id = serializers.CharField(required=False, allow_blank=True)
    notes = serializers.CharField(required=False, allow_blank=True)


class PaymentVerificationSerializer(serializers.Serializer):
    is_valid = serializers.BooleanField()
    notes = serializers.CharField(required=False, allow_blank=True)


class QRCodeSerializer(serializers.Serializer):
    qr_code = serializers.ImageField()
    qr_data = serializers.CharField()
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)
    payment_number = serializers.CharField()
