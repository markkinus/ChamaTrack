from django.db import models
from django.conf import settings

# Create your models here.
# represents a notification for a user
class Notification(models.Model):
    
    NOTIFICATION_TYPES = [
        ('contribution', 'Contribution'),
        ('loan', 'Loan'),
        ('repayment', 'Loan Repayment'),
        ('announcement', 'Announcement'),
        ('general', 'General'),
    ]
    
    # the user who will receive the notification
    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    
    title = models.CharField(max_length=150)
    message = models.TextField()
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES, default='general')
    
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Notification {self.id} for {self.recipient.username}: {self.title}"