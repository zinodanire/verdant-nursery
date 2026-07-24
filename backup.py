import os
import shutil
import zipfile
from datetime import datetime


BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


BACKUP_FOLDER = os.path.join(
    BASE_DIR,
    "backup"
)


os.makedirs(
    BACKUP_FOLDER,
    exist_ok=True
)



# اسم النسخة

timestamp = datetime.now().strftime(
    "%Y-%m-%d_%H-%M-%S"
)


backup_name = f"backup_{timestamp}"


temp_folder = os.path.join(
    BACKUP_FOLDER,
    backup_name
)



os.makedirs(
    temp_folder
)



# ==========================
# DATABASE
# ==========================

db = os.path.join(
    BASE_DIR,
    "db.sqlite3"
)


if os.path.exists(db):

    shutil.copy2(
        db,
        temp_folder
    )



# ==========================
# MEDIA
# ==========================

media = os.path.join(
    BASE_DIR,
    "media"
)


if os.path.exists(media):

    shutil.copytree(
        media,
        os.path.join(
            temp_folder,
            "media"
        )
    )



# ==========================
# ZIP
# ==========================

zip_file = os.path.join(
    BACKUP_FOLDER,
    backup_name
)


with zipfile.ZipFile(
    zip_file + ".zip",
    "w",
    zipfile.ZIP_DEFLATED
) as zipf:


    for root, dirs, files in os.walk(
        temp_folder
    ):

        for file in files:

            path = os.path.join(
                root,
                file
            )

            zipf.write(
                path,
                os.path.relpath(
                    path,
                    temp_folder
                )
            )



# حذف الملفات المؤقتة

shutil.rmtree(
    temp_folder
)



print(
    "Backup completed:"
)

print(
    zip_file + ".zip"
)