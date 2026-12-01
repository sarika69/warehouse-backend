
from django.db import transaction
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import OccupancyHistory, Shuttle

from .models import (
    Location,
    Pallet,
    Shuttle,
    PalletMovement,
)


@transaction.atomic
def load_pallet(
    pallet_number,
    barcode,
    product_name,
    quantity,
    destination_code,
    user
):
    destination = Location.objects.select_for_update().get(
        code=destination_code
    )
    update_shuttle_status('loading')
    if destination.is_transfer_point:
        raise ValidationError("A1 cannot store pallets.")

    if Pallet.objects.filter(location=destination).exists():
        raise ValidationError("This location is already occupied.")

    if Pallet.objects.filter(pallet_number=pallet_number).exists():
        raise ValidationError("Pallet number already exists.")

    if Pallet.objects.filter(barcode=barcode).exists():
        raise ValidationError("Barcode already exists.")

    pallet = Pallet(
        pallet_number=pallet_number,
        barcode=barcode,
        product_name=product_name,
        quantity=quantity,
        location=destination,
    )

    pallet.full_clean()
    pallet.save()

    PalletMovement.objects.create(
        pallet_number=pallet.pallet_number,
        barcode=pallet.barcode,
        product_name=pallet.product_name,
        quantity=pallet.quantity,
        action='load',
        from_location='A1',
        to_location=destination.code,
        performed_by=user,
    )
    update_daily_occupancy()
    update_shuttle_status('idle')
    return pallet


@transaction.atomic
def unload_pallet(location_code, user):
    location = Location.objects.select_for_update().get(
        code=location_code
    )
    update_shuttle_status('unloading')

    if location.is_transfer_point:
        raise ValidationError("A1 is not a storage location.")

    pallet = Pallet.objects.select_for_update().filter(
        location=location
    ).first()

    if pallet is None:
        raise ValidationError("This location is already empty.")

    PalletMovement.objects.create(
        pallet_number=pallet.pallet_number,
        barcode=pallet.barcode,
        product_name=pallet.product_name,
        quantity=pallet.quantity,
        action='unload',
        from_location=location.code,
        to_location='A1',
        performed_by=user,
    )

    pallet.delete()
    update_daily_occupancy()
    update_shuttle_status('idle')
    return {
        "message": "Pallet unloaded successfully.",
        "pallet_number": pallet.pallet_number,
        "location": location.code,
    }


def update_daily_occupancy():
    occupied = Pallet.objects.count()
    free = 24 - occupied

    OccupancyHistory.objects.update_or_create(
        date=timezone.localdate(),
        defaults={
            'occupied_count': occupied,
            'free_count': free,
        }
    )

def update_shuttle_status(status_value):
    shuttle = Shuttle.objects.first()

    if shuttle is None:
        shuttle = Shuttle.objects.create(
            shuttle_id='SHUTTLE-001',
            status='idle',
            battery_level=100
        )

    shuttle.status = status_value
    shuttle.save(update_fields=['status', 'updated_at'])