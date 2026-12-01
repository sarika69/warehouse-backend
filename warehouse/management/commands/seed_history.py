
from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from warehouse.models import OccupancyHistory, Pallet


class Command(BaseCommand):
    help = "Create seven days of reproducible demo occupancy history"

    def handle(self, *args, **kwargs):
        today = timezone.localdate()

        demo_occupancy = [5, 8, 10, 7, 12, 9]

        for days_ago, occupied in enumerate(
            reversed(demo_occupancy), start=1
        ):
            snapshot_date = today - timedelta(days=days_ago)

            OccupancyHistory.objects.update_or_create(
                date=snapshot_date,
                defaults={
                    'occupied_count': occupied,
                    'free_count': 24 - occupied,
                }
            )

        # Today's record always reflects actual current stock.
        occupied_today = Pallet.objects.count()

        OccupancyHistory.objects.update_or_create(
            date=today,
            defaults={
                'occupied_count': occupied_today,
                'free_count': 24 - occupied_today,
            }
        )

        self.stdout.write(
            self.style.SUCCESS(
                "Seven days of occupancy history are ready."
            )
        )
