import polib

files = [
    "locale/ar/LC_MESSAGES/django.po",
    "locale/fr/LC_MESSAGES/django.po",
]

for file in files:
    po = polib.pofile(file)
    mo_file = file.replace(".po", ".mo")
    po.save_as_mofile(mo_file)
    print("Created:", mo_file)