from rest_framework import serializers
from .models import Category, Product, ProductImage, ProductVariant, Wishlist


class CategorySerializer(serializers.ModelSerializer):
    children = serializers.SerializerMethodField()
    products_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'icon', 'image',
                  'parent', 'children', 'is_active', 'order', 'products_count']

    def get_children(self, obj):
        children = obj.children.filter(is_active=True)
        return CategorySerializer(children, many=True).data

    def get_products_count(self, obj):
        return obj.products.filter(status='approved', is_active=True).count()


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'icon', 'image', 'parent']


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'alt_text', 'is_primary', 'order']


class ProductVariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductVariant
        fields = ['id', 'name', 'sku', 'price', 'stock', 'attributes', 'is_active']


class ProductListSerializer(serializers.ModelSerializer):
    vendor_name = serializers.SerializerMethodField()
    vendor_store = serializers.SerializerMethodField()
    category_name = serializers.SerializerMethodField()
    primary_image = serializers.SerializerMethodField()
    discount_percentage = serializers.ReadOnlyField()
    is_in_stock = serializers.ReadOnlyField()

    class Meta:
        model = Product
        fields = ['id', 'name', 'slug', 'short_description', 'product_type',
                  'status', 'price', 'compare_price', 'discount_percentage', 'stock',
                  'is_in_stock', 'unit', 'is_featured', 'rating_average',
                  'rating_count', 'sales_count', 'vendor_name', 'vendor_store',
                  'category_name', 'primary_image', 'rejection_reason', 'attributes', 'created_at']

    def get_vendor_name(self, obj):
        return obj.vendor.get_full_name()

    def get_vendor_store(self, obj):
        if hasattr(obj.vendor, 'vendor_profile'):
            return obj.vendor.vendor_profile.store_name
        return None

    def get_category_name(self, obj):
        return obj.category.name if obj.category else None

    def get_primary_image(self, obj):
        primary = obj.images.filter(is_primary=True).first()
        if primary:
            return ProductImageSerializer(primary).data
        first = obj.images.first()
        if first:
            return ProductImageSerializer(first).data
        return None


class ProductDetailSerializer(serializers.ModelSerializer):
    vendor = serializers.SerializerMethodField()
    category = CategoryListSerializer(read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    variants = ProductVariantSerializer(many=True, read_only=True)
    discount_percentage = serializers.ReadOnlyField()
    is_in_stock = serializers.ReadOnlyField()
    is_wishlisted = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'name', 'slug', 'description', 'short_description',
                  'product_type', 'status', 'price', 'compare_price', 'cost_price',
                  'sku', 'stock', 'min_stock', 'unit', 'weight', 'is_featured',
                  'is_active', 'views_count', 'sales_count', 'rating_average',
                  'rating_count', 'tags', 'attributes', 'vendor', 'category', 'images',
                  'variants', 'discount_percentage', 'is_in_stock', 'is_wishlisted',
                  'created_at', 'updated_at']

    def get_vendor(self, obj):
        vendor = obj.vendor
        vendor_data = {
            'id': vendor.id,
            'name': vendor.get_full_name(),
            'avatar': vendor.avatar.url if vendor.avatar else None,
            'phone': vendor.phone,
            'address': vendor.address,
            'city': vendor.city,
        }
        if hasattr(vendor, 'vendor_profile'):
            profile = vendor.vendor_profile
            vendor_data.update({
                'store_name': profile.store_name,
                'store_slug': profile.store_slug,
                'rating_average': profile.rating_average,
                'total_sales': profile.total_sales,
                'phone': profile.phone or vendor.phone,
                'whatsapp': profile.whatsapp,
                'address': profile.address or vendor.address,
                'city': profile.city or vendor.city,
                'department': profile.department or vendor.department,
            })
        return vendor_data

    def get_is_wishlisted(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Wishlist.objects.filter(user=request.user, product=obj).exists()
        return False


class ProductCreateUpdateSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)
    uploaded_images = serializers.ListField(
        child=serializers.ImageField(), write_only=True, required=False
    )

    class Meta:
        model = Product
        fields = ['name', 'description', 'short_description', 'category',
                  'product_type', 'price', 'compare_price', 'cost_price',
                  'sku', 'stock', 'min_stock', 'unit', 'weight', 'is_featured',
                  'tags', 'attributes', 'images', 'uploaded_images']

    def create(self, validated_data):
        uploaded_images = validated_data.pop('uploaded_images', [])
        product = Product.objects.create(**validated_data)
        for idx, image in enumerate(uploaded_images):
            ProductImage.objects.create(
                product=product, image=image,
                is_primary=(idx == 0), order=idx
            )
        return product

    def update(self, instance, validated_data):
        uploaded_images = validated_data.pop('uploaded_images', [])
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        for idx, image in enumerate(uploaded_images):
            ProductImage.objects.create(
                product=instance, image=image, order=instance.images.count()
            )
        return instance


class WishlistSerializer(serializers.ModelSerializer):
    product = ProductListSerializer(read_only=True)
    product_id = serializers.UUIDField(write_only=True)

    class Meta:
        model = Wishlist
        fields = ['id', 'product', 'product_id', 'created_at']
        read_only_fields = ['id', 'created_at']
