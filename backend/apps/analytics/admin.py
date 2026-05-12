from django.contrib import admin
from .models import AnalyticsEvent, DailyStats


@admin.register(AnalyticsEvent)
class AnalyticsEventAdmin(admin.ModelAdmin):
    list_display = ['event_type', 'user_id', 'ip_address', 'created_at']
    list_filter = ['event_type']


@admin.register(DailyStats)
class DailyStatsAdmin(admin.ModelAdmin):
    list_display = ['date', 'total_orders', 'total_revenue', 'total_users', 'new_users']
