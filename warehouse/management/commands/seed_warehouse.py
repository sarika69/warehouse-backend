
from django.core.management.base import BaseCommand
from warehouse.models import Location


class Command(BaseCommand):
    help = "Create the 25 warehouse locations"

    def handle(self, *args, **kwargs):
        columns = ["A", "B", "C", "D", "E"]
        rows = range(1, 6)

        created_count = 0

        for column in columns:
            for row in rows:
                code = f"{column}{row}"

                location, created = Location.objects.get_or_create(
                    code=code,
                    defaults={
                        "is_transfer_point": code == "A1"
                    }
                )

                if created:
                    created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Warehouse locations ready. "
                f"{created_count} new locations created."
            )
        )
