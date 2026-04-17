from decouple import config

ENVIRONMENT = config('DJANGO_SETTINGS_MODULE', default='config.settings.development')

if 'production' in ENVIRONMENT:
    from .production import *
else:
    from .development import *
