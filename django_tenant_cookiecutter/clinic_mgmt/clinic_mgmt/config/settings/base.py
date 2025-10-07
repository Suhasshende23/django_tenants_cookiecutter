DEBUG = True

ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'clinic1.localhost', 'clinic2.localhost']



INSTALLED_APPS = [
    # Shared apps
    'django_tenants',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Your shared apps
    'core_users',
    'tenant_organizations',
]

TENANT_APPS = [
    'tenant_patients',
    'rest_framework',
]

TENANT_MODEL = "tenant_organizations.Organization"
TENANT_DOMAIN_MODEL = "tenant_organizations.Domain"
DATABASE_ROUTERS = ('django_tenants.routers.TenantSyncRouter',)

MIDDLEWARE = [
    'django_tenants.middleware.main.TenantMainMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

DATABASES = {
    'default': {
        'ENGINE': 'django_tenants.postgresql_backend',
        'NAME': 'clinic_db',
        'USER': 'postgres',
        'PASSWORD': 'Pass@1234',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

STATIC_URL = '/static/'
MEDIA_URL = '/media/'
