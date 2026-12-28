from django.db import models
from django.conf import settings
from chamas.models import Chama
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
# represents a loan application made by a member of a chama
class Loan(models.Model):
    
    STATUS_CHOICES = [
            ('pending', 'Pending'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected'),
            ('disbursed', 'Disbursed'),
            ('repaid', 'Fully Repaid'),
        ]
    
    # the chama to which the loan application belongs
    chama = models.ForeignKey(Chama, on_delete=models.PROTECT, related_name='loans' )
    
    # the member who applied for the loan
    borrower = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='loans')
    
    # the amount of the loan, interest rate, repayment period, and status of the loan application   
    amount = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0.01)])
    interest_rate = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0), MaxValueValidator(100)])
    repayment_period = models.PositiveIntegerField(help_text="Repayment period in months", validators=[MinValueValidator(1)])
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    application_date = models.DateTimeField(auto_now_add=True)
    approval_date = models.DateField(null=True, blank=True)
    disbursement_date = models.DateField(null=True, blank=True)
    due_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.borrower.username} - KSh {self.amount} ({self.status})"

# represents a repayment made towards a loan
class LoanRepayment(models.Model):
    loan = models.ForeignKey(Loan, on_delete=models.PROTECT, related_name='repayments')
    amount = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0.01)])
    payment_date = models.DateField()
    
    # the date and time when the repayment record was created
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Repayment of KSh {self.amount} for Loan ID {self.loan.id} on {self.payment_date}"