from django.db import models
from chamas.models import Chama
from django.conf import settings
from django.core.validators import MinValueValidator

# Create your models here.
# represents an expense incurred by a Chama
class Expense(models.Model):
    
    # category of the expense
    CATEGORY_CHOICES = [
        ('venue', 'Venue'),
        ('bank_charges', 'Bank Charges'),
        ('risk_fund', 'Risk Fund'),
        ('administration', 'Administration'),
        ('other', 'Other'),
    ]
    
    # the chama that incurred the expense
    chama = models.ForeignKey(Chama, on_delete=models.PROTECT, related_name='expenses')
    
    # the user who recorded the expense
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='recorded_expenses')
    
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0.01)])
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    date_incurred = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.title} - {self.amount} ({self.category})"
