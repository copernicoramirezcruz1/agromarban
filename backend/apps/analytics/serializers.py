from rest_framework import serializers
from .models import AnalyticsEvent, DailyStats


class AnalyticsEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalyticsEvent
        fields = '__all__'
        read_only_fields = ['id', 'created_at']


class DailyStatsSerializer(serializers.ModelSerializer):
    class Meta:
        model = DailyStats
        fields = '__all__'
        read_only_fields = ['id', 'created_at']


class DashboardStatsSerializer(serializers.Serializer):
    total_users = serializers.IntegerField()
    total_vendors = serializers.IntegerField()
    total_products = serializers.IntegerField()
    total_orders = serializers.IntegerField()
    total_revenue = serializers.DecimalField(max_digits=14, decimal_places=2)
    pending_vendors = serializers.IntegerField()
    pending_products = serializers.IntegerField()
    recent_orders = serializers.ListField()
    top_products = serializers.ListField()
    sales_chart = serializers.ListField()
