from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import permissions
from django.db.models import Sum, Count, Avg
from django.db.models.functions import TruncDate
from django.utils import timezone
from datetime import timedelta
from .models import AnalyticsEvent, DailyStats
from .serializers import AnalyticsEventSerializer, DailyStatsSerializer
from config.permissions import IsAdmin
from apps.orders.models import Order
from apps.users.models import User
from apps.products.models import Product
from apps.vendors.models import VendorProfile


class AnalyticsViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAdminUser]

    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        today = timezone.now().date()
        thirty_days_ago = today - timedelta(days=30)

        total_users = User.objects.count()
        total_vendors = VendorProfile.objects.filter(status='approved').count()
        total_products = Product.objects.filter(status='approved').count()
        total_orders = Order.objects.count()
        total_revenue = Order.objects.filter(status__in=['confirmed', 'delivered']).aggregate(
            total=Sum('total')
        )['total'] or 0
        pending_vendors = VendorProfile.objects.filter(status='pending').count()
        pending_products = Product.objects.filter(status='pending').count()

        recent_orders = Order.objects.order_by('-created_at')[:10].values(
            'id', 'order_number', 'total', 'status', 'created_at'
        )

        top_products = Product.objects.filter(status='approved').order_by('-sales_count')[:10].values(
            'id', 'name', 'price', 'sales_count', 'rating_average'
        )

        sales_chart = Order.objects.filter(
            created_at__date__gte=thirty_days_ago
        ).annotate(
            date=TruncDate('created_at')
        ).values('date').annotate(
            total=Sum('total'),
            count=Count('id')
        ).order_by('date')

        return Response({
            'total_users': total_users,
            'total_vendors': total_vendors,
            'total_products': total_products,
            'total_orders': total_orders,
            'total_revenue': str(total_revenue),
            'pending_vendors': pending_vendors,
            'pending_products': pending_products,
            'recent_orders': list(recent_orders),
            'top_products': list(top_products),
            'sales_chart': list(sales_chart),
        })

    @action(detail=False, methods=['get'])
    def vendor_stats(self, request):
        if not request.user.is_vendor:
            return Response({'error': 'No eres vendedor.'}, status=403)

        from apps.orders.models import OrderItem
        vendor = request.user

        total_products = Product.objects.filter(vendor=vendor).count()
        active_products = Product.objects.filter(vendor=vendor, status='approved').count()
        total_orders = OrderItem.objects.filter(vendor=vendor).values('order').distinct().count()
        total_revenue = OrderItem.objects.filter(vendor=vendor).aggregate(
            total=Sum('total_price')
        )['total'] or 0
        total_sales = OrderItem.objects.filter(vendor=vendor).aggregate(
            total=Sum('quantity')
        )['total'] or 0

        recent_orders = OrderItem.objects.filter(vendor=vendor).order_by('-created_at')[:10].values(
            'order__order_number', 'product_name', 'quantity', 'total_price', 'created_at'
        )

        return Response({
            'total_products': total_products,
            'active_products': active_products,
            'total_orders': total_orders,
            'total_revenue': str(total_revenue),
            'total_sales': total_sales,
            'recent_orders': list(recent_orders),
        })

    @action(detail=False, methods=['get'])
    def export_orders(self, request):
        from django.http import HttpResponse
        import csv

        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="orders_report.csv"'

        writer = csv.writer(response)
        writer.writerow(['Número', 'Comprador', 'Total', 'Estado', 'Fecha'])

        for order in Order.objects.all().order_by('-created_at'):
            writer.writerow([
                order.order_number,
                order.buyer.get_full_name(),
                order.total,
                order.get_status_display(),
                order.created_at.strftime('%Y-%m-%d %H:%M'),
            ])

        return response
