from django.contrib import admin
from .models import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'subject')