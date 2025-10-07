# config/settings/local.py
from .base import *

DEBUG = True

ALLOWED_HOSTS = [
    '127.0.0.1',
    'localhost',
    'clinic1.localhost',
]
