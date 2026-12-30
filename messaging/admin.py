from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'chama', 'sender', 'content', 'created_at')
    list_filter = ('chama', 'sender', 'created_at')
    search_fields = ('sender__username', 'content')
