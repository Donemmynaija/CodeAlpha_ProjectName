"""
Django Settings for Donemmynaija E-Commerce Store
Developed by Donemmynaija Software Development / Emmanuel Kolawole Adeyemi
"""
from pathlib import Path
from django.core.management.utils import get_random_secret_key

# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent.parent

# Unique secret key for local development
SECRET_KEY = get_random_secret_key()

# Show detailed errors while developing locally
DEBUG = True

ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

# Registered Django apps
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'Donemmynaija_store',  # Custom e-commerce app
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'Donemmynaija_project.urls'

# Template loader configuration (looks inside Donemmynaija_store/templates/)
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'Donemmynaija_store' / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'Donemmynaija_project.wsgi.application'

# SQLite database for storing products, users, and orders
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Africa/Lagos'
USE_I18N = True
USE_TZ = True

# Static files (CSS and JavaScript)
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    BASE_DIR / 'Donemmynaija_store' / 'static',
]

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
LOGIN_URL = 'Donemmynaija_login'