from rest_framework import viewsets, permissions
from drf_spectacular.utils import extend_schema, extend_schema_view
from .models import Product
from .serializers import ProductSerializer


class IsAdminUserRole(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return request.user and request.user.is_authenticated
        return request.user and request.user.is_authenticated and request.user.is_admin_user()


@extend_schema_view(
    list=extend_schema(summary='Listar productos'),
    retrieve=extend_schema(summary='Detalle de producto'),
    create=extend_schema(summary='Crear producto (admin)'),
    update=extend_schema(summary='Actualizar producto (admin)'),
    destroy=extend_schema(summary='Eliminar producto (admin)'),
)
class ProductViewSet(viewsets.ModelViewSet):
    queryset           = Product.objects.filter(is_active=True)
    serializer_class   = ProductSerializer
    permission_classes = [IsAdminUserRole]