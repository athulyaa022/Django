from django.contrib import admin

# Register your models here.

from .models import ContactMessage
from .models import Appointment

admin.site.register(ContactMessage)
admin.site.register(Appointment)