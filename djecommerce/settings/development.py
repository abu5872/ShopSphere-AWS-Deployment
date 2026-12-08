from .base import *

DEBUG = False

ALLOWED_HOSTS = ['44.222.28.6', 'localhost', '127.0.0.1']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'shopsphere_db',
        'USER': 'shopsphere_user',
        'PASSWORD': 'shopsphere_pass_2024',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

STRIPE_PUBLIC_KEY = 'pk_test_placeholder'
STRIPE_SECRET_KEY = 'sk_test_placeholder'
