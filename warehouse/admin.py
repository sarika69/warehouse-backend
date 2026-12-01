
from django.contrib import admin
from .models import Location, Pallet, Shuttle, OccupancyHistory, PalletMovement


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):

    list_display = (
        'code',
        'is_transfer_point',
        'created_at'
    )

    list_filter = ('is_transfer_point',)

    search_fields = ('code',)


@admin.register(Pallet)
class PalletAdmin(admin.ModelAdmin):

    list_display = (
        'pallet_number',
        'barcode',
        'product_name',
        'quantity',
        'location'
    )

    search_fields = (
        'pallet_number',
        'barcode',
        'product_name'
    )

@admin.register(Shuttle)
class ShuttleAdmin(admin.ModelAdmin):

    list_display = (
        'shuttle_id',
        'status',
        'battery_level',
        'updated_at'
    )

    list_filter = ('status',)

    search_fields = ('shuttle_id',)

@admin.register(OccupancyHistory)
class OccupancyHistoryAdmin(admin.ModelAdmin):

    list_display = (
        'date',
        'occupied_count',
        'free_count',
        'created_at'
    )

    list_filter = ('date',)
    ordering = ('-date',)

@admin.register(PalletMovement)
class PalletMovementAdmin(admin.ModelAdmin):

    list_display = (
        'pallet_number',
        'action',
        'from_location',
        'to_location',
        'performed_by',
        'created_at'
    )

    list_filter = ('action', 'created_at')

    search_fields = (
        'pallet_number',
        'barcode',
        'product_name'
    )

    readonly_fields = ('created_at',)