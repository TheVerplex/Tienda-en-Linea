from rest_framework import serializers
from .models import Order, OrderItem
from products.serializers import ProductSerializer


class OrderItemSerializer(serializers.ModelSerializer):
    product  = ProductSerializer(read_only=True)
    subtotal = serializers.SerializerMethodField()

    class Meta:
        model  = OrderItem
        fields = ['id', 'product', 'quantity', 'unit_price', 'subtotal']

    def get_subtotal(self, obj):
        return obj.get_subtotal()


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model  = Order
        fields = ['id', 'status', 'shipping_address', 'payment_method',
                  'total', 'items', 'created_at']
        read_only_fields = ['id', 'status', 'total', 'items', 'created_at']


class CreateOrderSerializer(serializers.Serializer):
    shipping_address = serializers.CharField()
    payment_method   = serializers.CharField()