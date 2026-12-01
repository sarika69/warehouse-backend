
from django.urls import path

from .views import (
    LocationListView,
    PalletListView,
    PalletDetailView,
    ShuttleListView,
    OccupancyHistoryListView,
    PalletMovementListView,
    CurrentOccupancyView,
    SevenDayOccupancyView
)
from .views import LoadPalletView, UnloadPalletView

urlpatterns = [
    path('locations/', LocationListView.as_view(), name='location-list'),

    path('pallets/', PalletListView.as_view(), name='pallet-list'),

    path('pallets/<int:pk>/', PalletDetailView.as_view(), name='pallet-detail'),

    path('shuttle/', ShuttleListView.as_view(), name='shuttle-list'),

    path('occupancy-history/', OccupancyHistoryListView.as_view(), name='occupancy-history'),

    path('movements/', PalletMovementListView.as_view(), name='movement-list'),
    
    path('load-pallet/', LoadPalletView.as_view(), name='load-pallet'),

    path('unload-pallet/', UnloadPalletView.as_view(), name='unload-pallet'),
    path('current-occupancy/',CurrentOccupancyView.as_view(),name='current-occupancy'),
    path('seven-day-occupancy/',SevenDayOccupancyView.as_view(),name='seven-day-occupancy'),
]

