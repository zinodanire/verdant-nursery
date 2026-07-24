import os
import shutil
import zipfile


BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


BACKUP_FOLDER = os.path.join(
    BASE_DIR,
    "backup"
)


# ==================================================
# اختيار آخر نسخة احتياطية تلقائيا
# ==================================================

backups = [

    f for f in os.listdir(BACKUP_FOLDER)

    if f.endswith(".zip")

]


if not backups:

    print("No backup files found")

    exit()



latest_backup = max(

    backups,

    key=lambda x: os.path.getctime(
        os.path.join(
            BACKUP_FOLDER,
            x
        )
    )

)



ZIP_PATH = os.path.join(

    BACKUP_FOLDER,

    latest_backup

)



print(
    "Using backup:",
    latest_backup
)




# ==================================================
# فك الضغط
# ==================================================

TEMP_FOLDER = os.path.join(

    BASE_DIR,

    "restore_temp"

)



if os.path.exists(TEMP_FOLDER):

    shutil.rmtree(
        TEMP_FOLDER
    )



os.makedirs(
    TEMP_FOLDER
)



with zipfile.ZipFile(

    ZIP_PATH,

    "r"

) as zip_ref:


    zip_ref.extractall(
        TEMP_FOLDER
    )





# ==================================================
# استرجاع قاعدة البيانات
# ==================================================

db_backup = os.path.join(

    TEMP_FOLDER,

    "db.sqlite3"

)



if os.path.exists(db_backup):


    shutil.copy2(

        db_backup,

        os.path.join(

            BASE_DIR,

            "db.sqlite3"

        )

    )



    print(
        "Database restored"
    )





# ==================================================
# استرجاع الصور
# ==================================================

media_backup = os.path.join(

    TEMP_FOLDER,

    "media"

)



if os.path.exists(media_backup):


    current_media = os.path.join(

        BASE_DIR,

        "media"

    )


    if os.path.exists(current_media):

        shutil.rmtree(
            current_media
        )


    shutil.copytree(

        media_backup,

        current_media

    )


    print(
        "Media restored"
    )





# ==================================================
# تنظيف الملفات المؤقتة
# ==================================================

shutil.rmtree(

    TEMP_FOLDER

)



print(
    "Restore completed successfully"
)