
from .base import *


# ==========================================
# Production Environment
# ==========================================

if APP_ENV != "production":
    raise ValueError(
        "Production settings require APP_ENV=production."
    )


DEBUG = False


# ==========================================
# Production Security
# ==========================================

if SECRET_KEY == "django-insecure-development-only-key":
    raise ValueError(
        "DJANGO_SECRET_KEY must be configured for production."
    )

if not ALLOWED_HOSTS:
    raise ValueError(
        "DJANGO_ALLOWED_HOSTS must be configured for production."
    )


SECURE_SSL_REDIRECT = True

SESSION_COOKIE_SECURE = True

CSRF_COOKIE_SECURE = True

SECURE_CONTENT_TYPE_NOSNIFF = True

SECURE_HSTS_SECONDS = 31536000

SECURE_HSTS_INCLUDE_SUBDOMAINS = True

SECURE_HSTS_PRELOAD = True


# ==========================================
# CSRF Trusted Origins
# ==========================================

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "DJANGO_CSRF_TRUSTED_ORIGINS",
        "",
    ).split(",")
    if origin.strip()
]
