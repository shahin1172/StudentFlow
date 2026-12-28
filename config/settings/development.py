
from .base import *


# ==========================================
# Development Environment
# ==========================================

if APP_ENV != "development":
    raise ValueError(
        "Development settings require APP_ENV=development."
    )


DEBUG = True


# ==========================================
# Development Hosts
# ==========================================

ALLOWED_HOSTS = [
    "localhost",
    "127.0.0.1",
]


# ==========================================
# Development Security
# ==========================================

SECURE_SSL_REDIRECT = False
