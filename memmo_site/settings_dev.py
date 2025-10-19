"""
Development settings for memmo.info
Local use only. Debug & relaxed security.
"""

from pathlib import Path
import os
from django.core.management.utils import get_random_secret_key
from dotenv import load_dotenv

# === Base ===
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")  # .env в корне проекта (рядом с manage.py)

# === Security / Debug ===
SECRET_KEY = os.getenv("SECRET_KEY", get_random_secret_key())
DEBUG = True
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "185.162.86.132,localhost,127.0.0.1").split(",")

# === Installed apps ===
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "memmo",
    # "debug_toolbar",  # (опционально) Django Debug Toolbar
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    # WhiteNoise можно включить, но не обязателен:
    # "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    # "debug_toolbar.middleware.DebugToolbarMiddleware",  # опционально
]

ROOT_URLCONF = "memmo_site.urls"
WSGI_APPLICATION = "memmo_site.wsgi.application"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "memmo" / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# === Database (SQLite для dev) ===
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# === Static files (упрощённо) ===
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"   # для collectstatic
STATICFILES_DIRS = []  # можно оставить пустым; шаблоны используют {% static %} 

# === I18N ===
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# === Dev security (без жёстких правил HTTPS) ===
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

# === Debug Toolbar (опционально) ===
INTERNAL_IPS = ["127.0.0.1", "localhost"]

# === Logging ===
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "DEBUG"},
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
