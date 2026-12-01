
from django.db import models
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError


# 1. Warehouse Location Model
class Location(models.Model):

    code = models.CharField(
        max_length=2,
        unique=True
    )

    is_transfer_point = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.code


# 2. Pallet Model
class Pallet(models.Model):

    pallet_number = models.CharField(
        max_length=50,
        unique=True
    )

    barcode = models.CharField(
        max_length=100,
        unique=True
    )

    product_name = models.CharField(
        max_length=200
    )

    quantity = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    location = models.OneToOneField(
        Location,
        on_delete=models.PROTECT,
        related_name='pallet'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def clean(self):
        if self.location and self.location.is_transfer_point:
            raise ValidationError(
                "A1 is a transfer point and cannot store pallets."
            )

    def __str__(self):
        return f"{self.pallet_number} - {self.product_name}"



# 3. Shuttle Model
class Shuttle(models.Model):

    STATUS_CHOICES = [
        ('idle', 'Idle'),
        ('moving', 'Moving'),
        ('loading', 'Loading'),
        ('unloading', 'Unloading'),
    ]

    shuttle_id = models.CharField(
        max_length=50,
        unique=True,
        default='SHUTTLE-001'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='idle'
    )

    battery_level = models.PositiveIntegerField(
        default=100,
        validators=[
            MinValueValidator(0),
            # Maximum battery level is validated separately below.
        ]
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def clean(self):
        if self.battery_level > 100:
            raise ValidationError(
                "Battery level cannot exceed 100%."
            )

    def __str__(self):
        return f"{self.shuttle_id} - {self.status}"



# 4. Occupancy History Model
class OccupancyHistory(models.Model):

    date = models.DateField(
        unique=True
    )

    occupied_count = models.PositiveIntegerField(
        default=0
    )

    free_count = models.PositiveIntegerField(
        default=24
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def clean(self):
        if self.occupied_count + self.free_count != 24:
            raise ValidationError(
                "Occupied and free locations must total 24."
            )

    def __str__(self):
        return f"{self.date} - {self.occupied_count} occupied"



# 5. Pallet Movement History Model
class PalletMovement(models.Model):

    ACTION_CHOICES = [
        ('load', 'Load'),
        ('unload', 'Unload'),
    ]

    pallet_number = models.CharField(max_length=50)
    barcode = models.CharField(max_length=100)
    product_name = models.CharField(max_length=200)
    quantity = models.PositiveIntegerField()

    action = models.CharField(
        max_length=10,
        choices=ACTION_CHOICES
    )

    from_location = models.CharField(
        max_length=2,
        blank=True
    )

    to_location = models.CharField(
        max_length=2,
        blank=True
    )

    performed_by = models.ForeignKey(
        'auth.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.pallet_number} - {self.action}"
