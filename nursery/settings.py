"""
Django settings for nursery project.
"""

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


# ----------------------------------------------------
# Security
# ----------------------------------------------------

SECRET_KEY = "django-insecure-change-this-key

DEBUG = False

ALLOWED_HOSTS = ["*"]

# ----------------------------------------------------
# Applications
# ----------------------------------------------------

INSTALLED_APPS = [

    "django.contrib.admin",

    "django.contrib.auth",

    "django.contrib.contenttypes",

    "django.contrib.sessions",

    "django.contrib.messages",

    "django.contrib.staticfiles",


    # Project apps
    "core",

    "products",

    "cart",

    "orders",

    "dashboard",

    "accounts",

]



# ----------------------------------------------------
# Middleware
# ----------------------------------------------------

MIDDLEWARE = [

    "django.middleware.security.SecurityMiddleware",

    "django.contrib.sessions.middleware.SessionMiddleware",

    # نظام اللغات
    "django.middleware.locale.LocaleMiddleware",

    "django.middleware.common.CommonMiddleware",

    "django.middleware.csrf.CsrfViewMiddleware",

    "django.contrib.auth.middleware.AuthenticationMiddleware",

    "django.contrib.messages.middleware.MessageMiddleware",

    "django.middleware.clickjacking.XFrameOptionsMiddleware",

]



# ----------------------------------------------------
# URLs
# ----------------------------------------------------

ROOT_URLCONF = "nursery.urls"



# ----------------------------------------------------
# Templates
# ----------------------------------------------------

TEMPLATES = [

    {

        "BACKEND": "django.template.backends.django.DjangoTemplates",

        "DIRS": [

            BASE_DIR / "templates",

        ],

        "APP_DIRS": True,


        "OPTIONS": {

            "context_processors": [

                "django.template.context_processors.request",

                "django.contrib.auth.context_processors.auth",

                "django.contrib.messages.context_processors.messages",


                # إعدادات الموقع من Dashboard
                "core.context_processors.site_settings",

            ],

        },

    },

]



WSGI_APPLICATION = "nursery.wsgi.application"



# ----------------------------------------------------
# Database
# ----------------------------------------------------

DATABASES = {

    "default": {

        "ENGINE": "django.db.backends.sqlite3",

        "NAME": BASE_DIR / "db.sqlite3",

    }

}



# ----------------------------------------------------
# Password Validation
# ----------------------------------------------------

AUTH_PASSWORD_VALIDATORS = [

    {
        "NAME":
        "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },


    {
        "NAME":
        "django.contrib.auth.password_validation.MinimumLengthValidator",
    },


    {
        "NAME":
        "django.contrib.auth.password_validation.CommonPasswordValidator",
    },


    {
        "NAME":
        "django.contrib.auth.password_validation.NumericPasswordValidator",
    },

]



# ----------------------------------------------------
# Internationalization (Arabic / French)
# ----------------------------------------------------

# اللغة الافتراضية
LANGUAGE_CODE = "ar"


# اللغات المتوفرة
LANGUAGES = [

    ("ar", "العربية"),

    ("fr", "Français"),

]


# مكان ملفات الترجمة
LOCALE_PATHS = [

    BASE_DIR / "locale",

]


USE_I18N = True


USE_TZ = True


TIME_ZONE = "Africa/Algiers"



# حفظ اللغة في الكوكيز
LANGUAGE_COOKIE_NAME = "django_language"



# ----------------------------------------------------
# Static Files
# ----------------------------------------------------

STATIC_URL = "/static/"


STATICFILES_DIRS = [

    BASE_DIR / "static",

]


STATIC_ROOT = BASE_DIR / "staticfiles"



# ----------------------------------------------------
# Media Files
# ----------------------------------------------------

MEDIA_URL = "/media/"


MEDIA_ROOT = BASE_DIR / "media"



# ----------------------------------------------------
# Default Primary Key
# ----------------------------------------------------

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"



# ----------------------------------------------------
# Authentication
# ----------------------------------------------------

LOGIN_URL = "login"
STATIC_ROOT = BASE_DIR / "staticfiles"