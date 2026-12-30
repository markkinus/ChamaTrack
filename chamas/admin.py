from django.contrib import admin
from .models import *
# Register your models here.
@admin.register(Chama)
class ChamaAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_by', 'created_at', 'updated_at')
    search_fields = ('name', 'description', 'created_by__email')
    list_filter = ('created_at', 'updated_at')
    
@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ('chama', 'user', 'role', 'joined_at')
    search_fields = ('chama__name', 'user__email', 'role')
    list_filter = ('role', 'chama', 'joined_at')
