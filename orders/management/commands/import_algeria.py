import csv
import os

from django.conf import settings
from django.core.management.base import BaseCommand

from orders.models import Wilaya, Commune


class Command(BaseCommand):
    help = "Import Algeria Wilayas & Communes"

    def handle(self, *args, **kwargs):

        csv_path = os.path.join(
            settings.BASE_DIR,
            "orders",
            "data",
            "algeria.csv"
        )

        if not os.path.exists(csv_path):
            self.stdout.write(
                self.style.ERROR(
                    f"File not found: {csv_path}"
                )
            )
            return

        Commune.objects.all().delete()
        Wilaya.objects.all().delete()

        wilayas = {}

        with open(csv_path, encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row in reader:

                code = row["wilaya_code"].strip()

                if code not in wilayas:

                    wilaya = Wilaya.objects.create(
                        name_ar=row["wilaya_name"].strip(),
                        name_fr=row["wilaya_name_ascii"].strip(),
                    )

                    wilayas[code] = wilaya

                Commune.objects.create(
                    wilaya=wilayas[code],
                    name_ar=row["commune_name"].strip(),
                    name_fr=row["commune_name_ascii"].strip(),
                )

        self.stdout.write(
            self.style.SUCCESS(
                "Wilayas & Communes imported successfully."
            )
        )