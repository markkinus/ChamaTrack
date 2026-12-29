from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'amount', 'category', 'date_incurred', 'chama', 'recorded_by')
    list_filter = ('category', 'date_incurred', 'chama')
    search_fields = ('title', 'description', 'chama__name', 'recorded_by__username')
