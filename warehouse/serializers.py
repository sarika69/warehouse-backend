
from rest_framework import serializers

from .models import (
    Location,
    Pallet,
    Shuttle,
    OccupancyHistory,
    PalletMovement
)


class LocationSerializer(serializers.ModelSerializer):

    is_occupied = serializers.SerializerMethodField()

    class Meta:
        model = Location
        fields = [
            'id',
            'code',
            'is_transfer_point',
            'is_occupied',
        ]

    def get_is_occupied(self, obj):
        return Pallet.objects.filter(location=obj).exists()


class PalletSerializer(serializers.ModelSerializer):

    location_code = serializers.CharField(
        source='location.code',
        read_only=True
    )

    class Meta:
        model = Pallet
        fields = [
            'id',
            'pallet_number',
            'barcode',
            'product_name',
            'quantity',
            'location',
            'location_code',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']


class ShuttleSerializer(serializers.ModelSerializer):

    class Meta:
        model = Shuttle
        fields = [
            'id',
            'shuttle_id',
            'status',
            'battery_level',
            'updated_at',
        ]
        read_only_fields = ['id', 'updated_at']


class OccupancyHistorySerializer(serializers.ModelSerializer):

    class Meta:
        model = OccupancyHistory
        fields = [
            'id',
            'date',
            'occupied_count',
            'free_count',
        ]


class PalletMovementSerializer(serializers.ModelSerializer):

    class Meta:
        model = PalletMovement
        fields = [
            'id',
            'pallet_number',
            'barcode',
            'product_name',
            'quantity',
            'action',
            'from_location',
            'to_location',
            'performed_by',
            'created_at',
        ]
        read_only_fields = fields


class LoadPalletSerializer(serializers.Serializer):
    pallet_number = serializers.CharField(max_length=50)
    barcode = serializers.CharField(max_length=100)
    product_name = serializers.CharField(max_length=200)
    quantity = serializers.IntegerField(min_value=1)
    destination_code = serializers.CharField(max_length=2)


class UnloadPalletSerializer(serializers.Serializer):
    location_code = serializers.CharField(max_length=2)
