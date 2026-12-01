from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsAdminOrAuditor
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.exceptions import ValidationError
from django.http import Http404
from datetime import timedelta
from django.utils import timezone

from accounts.permissions import IsAdminOrTechnician
from .serializers import LoadPalletSerializer, UnloadPalletSerializer
from .services import load_pallet, unload_pallet

from .models import (
    Location,
    Pallet,
    Shuttle,
    OccupancyHistory,
    PalletMovement
)

from .serializers import (
    LocationSerializer,
    PalletSerializer,
    ShuttleSerializer,
    OccupancyHistorySerializer,
    PalletMovementSerializer
)


# 1. Display all warehouse locations
class LocationListView(generics.ListAPIView):
    queryset = Location.objects.all().order_by('code')
    serializer_class = LocationSerializer
    permission_classes = [IsAuthenticated]


# 2. Display all pallets
class PalletListView(generics.ListAPIView):
    queryset = Pallet.objects.select_related('location').all()
    serializer_class = PalletSerializer
    permission_classes = [IsAuthenticated]


# 3. Display details of one pallet
class PalletDetailView(generics.RetrieveAPIView):
    queryset = Pallet.objects.select_related('location').all()
    serializer_class = PalletSerializer
    permission_classes = [IsAuthenticated]


# 4. Display shuttle information
class ShuttleListView(generics.ListAPIView):
    queryset = Shuttle.objects.all()
    serializer_class = ShuttleSerializer
    permission_classes = [IsAuthenticated]


# 5. Display occupancy history
class OccupancyHistoryListView(generics.ListAPIView):
    queryset = OccupancyHistory.objects.all().order_by('-date')
    serializer_class = OccupancyHistorySerializer
    permission_classes = [IsAdminOrAuditor]


# 6. Display pallet movement history
class PalletMovementListView(generics.ListAPIView):
    queryset = PalletMovement.objects.all().order_by('-created_at')
    serializer_class = PalletMovementSerializer
    permission_classes = [IsAuthenticated]


class LoadPalletView(APIView):
    permission_classes = [IsAdminOrTechnician]

    def post(self, request):
        serializer = LoadPalletSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            pallet = load_pallet(
                **serializer.validated_data,
                user=request.user
            )

            return Response(
                PalletSerializer(pallet).data,
                status=status.HTTP_201_CREATED
            )

        except (ValidationError, Location.DoesNotExist) as error:
            message = (
                error.messages
                if isinstance(error, ValidationError)
                else "Destination location not found."
            )
            return Response(
                {"error": message},
                status=status.HTTP_400_BAD_REQUEST
            )


class UnloadPalletView(APIView):
    permission_classes = [IsAdminOrTechnician]

    def post(self, request):
        serializer = UnloadPalletSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            result = unload_pallet(
                **serializer.validated_data,
                user=request.user
            )

            return Response(result, status=status.HTTP_200_OK)

        except (ValidationError, Location.DoesNotExist) as error:
            message = (
                error.messages
                if isinstance(error, ValidationError)
                else "Location not found."
            )
            return Response(
                {"error": message},
                status=status.HTTP_400_BAD_REQUEST
            )


class CurrentOccupancyView(APIView):
    permission_classes = [IsAdminOrAuditor]

    def get(self, request):
        total_locations = Location.objects.filter(
            is_transfer_point=False
        ).count()

        occupied_locations = Pallet.objects.count()

        free_locations = total_locations - occupied_locations

        occupancy_percentage = (
            round((occupied_locations / total_locations) * 100, 2)
            if total_locations > 0 else 0
        )

        return Response({
            "total_locations": total_locations,
            "occupied_locations": occupied_locations,
            "free_locations": free_locations,
            "occupancy_percentage": occupancy_percentage,
        })


class SevenDayOccupancyView(APIView):
    permission_classes = [IsAdminOrAuditor]

    def get(self, request):
        today = timezone.localdate()
        start_date = today - timedelta(days=6)

        history = OccupancyHistory.objects.filter(
            date__gte=start_date,
            date__lte=today
        ).order_by('date')

        data = []

        for record in history:
            percentage = (
                round((record.occupied_count / 24) * 100, 2)
            )

            data.append({
                "date": record.date,
                "occupied_count": record.occupied_count,
                "free_count": record.free_count,
                "occupancy_percentage": percentage,
            })

        return Response({
            "total_storage_locations": 24,
            "history": data,
        })
