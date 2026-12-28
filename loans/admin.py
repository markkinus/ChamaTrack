from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    
    # display the fields in the admin interface
    list_display = ('id', 'chama', 'borrower', 'amount', 'interest_rate', 'repayment_period', 'status', 'application_date', 'approval_date', 'disbursement_date', 'due_date')
    list_filter = ('status', 'chama')
    search_fields = ('borrower__username', 'chama__name')
    
@admin.register(LoanRepayment)
class LoanRepaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'loan', 'amount', 'payment_date')
    list_filter = ('payment_date',)
    search_fields = ('loan__borrower__username',)
