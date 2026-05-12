from rest_framework import serializers
from .models import VendorProfile, VendorDocument
from apps.users.serializers import UserSerializer


class VendorDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = VendorDocument
        fields = ['id', 'document_type', 'file', 'description', 'created_at']


class VendorProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    documents = VendorDocumentSerializer(many=True, read_only=True)
    is_approved = serializers.ReadOnlyField()

    class Meta:
        model = VendorProfile
        fields = ['id', 'user', 'store_name', 'store_slug', 'description',
                  'logo', 'banner', 'status', 'is_featured', 'is_approved',
                  'rating_average', 'total_sales', 'total_products',
                  'commission_rate', 'business_name', 'tax_id', 'bank_name',
                  'bank_account', 'address', 'city', 'department',
                  'latitude', 'longitude', 'phone', 'whatsapp',
                  'rejection_reason', 'documents', 'created_at', 'updated_at']
        read_only_fields = ['user', 'status', 'approved_at', 'rating_average',
                           'total_sales', 'total_products', 'rejection_reason']


class VendorCreateSerializer(serializers.Serializer):
    store_name = serializers.CharField(max_length=200)
    description = serializers.CharField(required=False, allow_blank=True)
    business_name = serializers.CharField(max_length=200, required=False, allow_blank=True)
    tax_id = serializers.CharField(max_length=50, required=False, allow_blank=True)
    bank_name = serializers.CharField(max_length=100, required=False, allow_blank=True)
    bank_account = serializers.CharField(max_length=50, required=False, allow_blank=True)
    address = serializers.CharField(required=False, allow_blank=True)
    city = serializers.CharField(max_length=100, required=False, allow_blank=True)
    department = serializers.CharField(max_length=100, required=False, allow_blank=True)
    phone = serializers.CharField(max_length=20, required=False, allow_blank=True)
    whatsapp = serializers.CharField(max_length=20, required=False, allow_blank=True)
    logo = serializers.ImageField(required=False)
    banner = serializers.ImageField(required=False)


class VendorApprovalSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=['approved', 'rejected'])
    rejection_reason = serializers.CharField(required=False, allow_blank=True)


class VendorListSerializer(serializers.ModelSerializer):
    user_name = serializers.SerializerMethodField()
    is_approved = serializers.ReadOnlyField()

    class Meta:
        model = VendorProfile
        fields = ['id', 'store_name', 'store_slug', 'description', 'logo',
                  'status', 'is_featured', 'is_approved', 'rating_average',
                  'total_sales', 'total_products', 'city', 'department',
                  'user_name', 'created_at']

    def get_user_name(self, obj):
        return obj.user.get_full_name()
