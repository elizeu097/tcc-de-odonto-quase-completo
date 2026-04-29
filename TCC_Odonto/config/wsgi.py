import os
from django.core.wsgi import get_wsgi_application

# Isso diz ao Django onde estão as suas configurações
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()