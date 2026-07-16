import polib
import os


languages = [
    "ar",
    "fr",
]


translations = {
    "ar": {
        "مشتل الأطلس": "مشتل الأطلس",
        "البليدي": "البليدي",
        "الرئيسية": "الرئيسية",
        "المنتجات": "المنتجات",
        "خدماتنا": "خدماتنا",
        "من نحن": "من نحن",
        "اتصل بنا": "اتصل بنا",
        "واتساب": "واتساب",
    },

    "fr": {
        "مشتل الأطلس": "Pépinière Atlas",
        "البليدي": "Blida",
        "الرئيسية": "Accueil",
        "المنتجات": "Produits",
        "خدماتنا": "Nos services",
        "من نحن": "À propos",
        "اتصل بنا": "Contact",
        "واتساب": "WhatsApp",
    }
}


for lang in languages:

    path = f"locale/{lang}/LC_MESSAGES/django.po"

    os.makedirs(
        os.path.dirname(path),
        exist_ok=True
    )

    po = polib.POFile()

    for source, target in translations[lang].items():

        entry = polib.POEntry(
            msgid=source,
            msgstr=target
        )

        po.append(entry)


    po.save(path)

    po.save_as_mofile(
        path.replace(".po", ".mo")
    )


    print("Created", lang)