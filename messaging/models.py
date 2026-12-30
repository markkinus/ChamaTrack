from django.db import models
from django.conf import settings
from chamas.models import Chama

# Create your models here.
# Represents a message sent within a chama
class Message(models.Model):
    
    # the chama to which the message belongs
    chama = models.ForeignKey(Chama, on_delete=models.CASCADE, related_name='messages')
    
    # the user who sent the message
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='sent_messages')
    
    # the actual content of the message
    content = models.TextField()
    
    # when the message was sent
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'Message from {self.sender} to {self.chama} at {self.created_at}'
