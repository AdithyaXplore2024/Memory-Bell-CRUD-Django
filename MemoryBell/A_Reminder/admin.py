from django.contrib import admin
# from the models.py file import Memory
from .models import Memory

# Registering the Memory model with the admin site
admin.site.register(Memory)
