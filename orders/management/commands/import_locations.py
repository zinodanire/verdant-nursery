import csv

from django.core.management.base import BaseCommand

from orders.models import Wilaya, Commune


class Command(BaseCommand):

    help = "Import Algerian wilayas and communes"


    def handle(self, *args, **kwargs):

        path = "data/algeeria.csv"


        with open(
            path,
            encoding="utf-8"
        ) as file:


            reader = csv.DictReader(file)


            wilayas = {}


            for row in reader:


                wilaya_ar = row["wilaya_name"].strip()

                wilaya_fr = row["wilaya_name_ascii"].strip()



                if wilaya_ar not in wilayas:


                    wilaya, created = Wilaya.objects.get_or_create(

                        name_ar=wilaya_ar,

                        defaults={

                            "name_fr": wilaya_fr

                        }

                    )


                    wilayas[wilaya_ar] = wilaya



                else:

                    wilaya = wilayas[wilaya_ar]




                Commune.objects.get_or_create(

                    wilaya=wilaya,

                    name_ar=row["commune_name"].strip(),

                    defaults={

                        "name_fr": row["commune_name_ascii"].strip()

                    }

                )


        self.stdout.write(

            self.style.SUCCESS(

                "Locations imported successfully"

            )

        )