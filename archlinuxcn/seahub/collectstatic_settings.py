# Minimal Django settings used only to run collectstatic on seahub's static
# sources so that media/assets can be regenerated after rebuilding the
# frontend, without having to import seahub (and all of its dependencies).
# Must match the static file settings in seahub/settings.py.
import os

_root = os.environ['SEAHUB_ROOT']

SECRET_KEY = 'collectstatic-only'
INSTALLED_APPS = ['django.contrib.staticfiles']
STATIC_URL = '/media/assets/'
STATIC_ROOT = os.path.join(_root, 'media', 'assets')
STATICFILES_DIRS = [os.path.join(_root, 'static'),
                    os.path.join(_root, 'frontend', 'build')]
STORAGES = {
    'default': {
        'BACKEND': 'django.core.files.storage.FileSystemStorage',
    },
    'staticfiles': {
        'BACKEND': 'django.contrib.staticfiles.storage.ManifestStaticFilesStorage',
    },
}
