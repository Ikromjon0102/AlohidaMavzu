from django.contrib import admin
from .models import Expert

@admin.register(Expert)
class ExpertAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'profession')
    prepopulated_fields = {'slug': ('full_name',)}
    search_fields = ('full_name', 'profession')