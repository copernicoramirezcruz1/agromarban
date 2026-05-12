from rest_framework import serializers
from .models import Review, ReviewImage, ReviewHelpful


class ReviewImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewImage
        fields = ['id', 'image']


class ReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.SerializerMethodField()
    user_avatar = serializers.SerializerMethodField()
    images = ReviewImageSerializer(many=True, read_only=True)
    is_helpful = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = ['id', 'product', 'user', 'user_name', 'user_avatar', 'rating',
                  'title', 'comment', 'is_verified_purchase', 'is_approved',
                  'helpful_count', 'is_helpful', 'images', 'created_at']
        read_only_fields = ['id', 'user', 'is_verified_purchase', 'is_approved',
                           'helpful_count', 'created_at']

    def get_user_name(self, obj):
        return obj.user.get_full_name()

    def get_user_avatar(self, obj):
        if obj.user.avatar:
            return obj.user.avatar.url
        return None

    def get_is_helpful(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return ReviewHelpful.objects.filter(review=obj, user=request.user).exists()
        return False


class ReviewCreateSerializer(serializers.Serializer):
    product_id = serializers.UUIDField()
    rating = serializers.IntegerField(min_value=1, max_value=5)
    title = serializers.CharField(max_length=200, required=False, allow_blank=True)
    comment = serializers.CharField()
    images = serializers.ListField(
        child=serializers.ImageField(), required=False, max_length=5
    )
