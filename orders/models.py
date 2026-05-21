from django.db import models
from django.conf import settings
from products.models import Product


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING   = 'pending',   'Pendiente'
        COMPLETED = 'completed', 'Completada'
        CANCELLED = 'cancelled', 'Cancelada'

    user             = models.ForeignKey(
                           settings.AUTH_USER_MODEL,
                           on_delete=models.CASCADE,
                           related_name='orders'
                       )
    status           = models.CharField(
                           max_length=10,
                           choices=Status.choices,
                           default=Status.PENDING
                       )
    shipping_address = models.TextField()
    payment_method   = models.CharField(max_length=100)
    total            = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at       = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Orden #{self.id} - {self.user.username} - {self.status}'

    class Meta:
        ordering = ['-created_at']


class OrderItem(models.Model):
    order      = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product    = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity   = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    def get_subtotal(self):
        return self.unit_price * self.quantity

    def __str__(self):
        return f'{self.quantity} x {self.product.name}'