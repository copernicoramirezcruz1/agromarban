from rest_framework import viewsets
from rest_framework import permissions
from apps.products.models import Category
from apps.products.serializers import CategorySerializer


class AdminCategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAdminUser]
