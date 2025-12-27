from django.db import models
import uuid

class DeliveryAgent(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    vehicle_details = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class DeliveryOrder(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('PICKED', 'Picked Up'),
        ('IN_TRANSIT', 'In Transit'),
        ('DELIVERED', 'Delivered'),
        ('CANCELLED', 'Cancelled'),
    ]

    tracking_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    sender = models.CharField(max_length=100)
    recipient = models.CharField(max_length=100)
    pickup_address = models.TextField()
    delivery_address = models.TextField()
    weight = models.FloatField()
    delivery_type = models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    agent = models.ForeignKey(DeliveryAgent, null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return str(self.tracking_id)
