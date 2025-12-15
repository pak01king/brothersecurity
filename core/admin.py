from django.contrib import admin
from .models import ContactRequest
# Register your models here.



@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "service", "created_at")
    search_fields = ("name", "phone", "service")
