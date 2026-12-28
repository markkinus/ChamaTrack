from django.contrib import admin
from .models import *

# Register your models here.
# customize the admin interface for the Contribution model
@admin.register(Contribution)
class ContributionAdmin(admin.ModelAdmin):
    
    # columns to display in the admin list view
    list_display = ('id', 'chama', 'member', 'amount', 'payment_method','status', 'payment_date')
    
    # fields to filter by in the admin list view
    list_filter = ('chama', 'member', 'payment_method', 'status')
    
    # fields that administrators can search by in the admin list view
    search_fields = ('member__username', 'reference')
