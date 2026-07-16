import csv
import os

from django.core.management.base import BaseCommand

from orders.models import Wilaya, Commune


class Command(BaseCommand):

    help = "Import Algeria wilayas and communes"


    def handle(self, *args, **kwargs):

        file_path = os.path.join(
            "orders",
            "data",
            "algeria.csv"
        )


        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:


            reader = csv.DictReader(file)


            for row in reader:


                wilaya_name = row["wilaya_name"].strip()

                commune_name = row["commune_name"].strip()



                wilaya, created = Wilaya.objects.get_or_create(
                    name=wilaya_name
                )


                Commune.objects.get_or_create(
                    wilaya=wilaya,
                    name=commune_name
                )



        self.stdout.write(
            self.style.SUCCESS(
                "تم استيراد الولايات والبلديات بنجاح ✅"
            )
        )