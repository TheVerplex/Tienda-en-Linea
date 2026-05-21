from rest_framework import status, mixins
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet
from drf_spectacular.utils import extend_schema
from .models import Order, OrderItem
from .serializers import OrderSerializer, CreateOrderSerializer
from cart.models import Cart


class OrderViewSet(mixins.ListModelMixin,
                   mixins.RetrieveModelMixin,
                   GenericViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class   = OrderSerializer

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

    @extend_schema(summary='Listar órdenes del usuario')
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @extend_schema(summary='Detalle de una orden')
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @extend_schema(summary='Crear orden desde el carrito', request=CreateOrderSerializer)
    @action(detail=False, methods=['post'], url_path='create-from-cart')
    def create_from_cart(self, request):
        serializer = CreateOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            cart = Cart.objects.get(user=request.user)
        except Cart.DoesNotExist:
            return Response({'error': 'Carrito vacío'}, status=status.HTTP_400_BAD_REQUEST)

        if not cart.items.exists():
            return Response({'error': 'El carrito está vacío'}, status=status.HTTP_400_BAD_REQUEST)

        order = Order.objects.create(
            user             = request.user,
            shipping_address = serializer.validated_data['shipping_address'],
            payment_method   = serializer.validated_data['payment_method'],
            total            = cart.get_total(),
        )

        for item in cart.items.all():
            OrderItem.objects.create(
                order      = order,
                product    = item.product,
                quantity   = item.quantity,
                unit_price = item.product.price,
            )

        cart.items.all().delete()

        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)