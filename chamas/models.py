from django.db import models
from django.conf import settings

# Create your models here.
# chama model to represent a group of users
class Chama(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='created_chamas')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
# Membership model to represent the relationship between users and chamas with roles
class Membership(models.Model):
    ROLE_CHOICES = [
        ('chairperson', 'Chairperson'),
        ('treasurer', 'Treasurer'),
        ('secretary', 'Secretary'),
        ('member', 'Member'),
    ]
    
    chama = models.ForeignKey(Chama, on_delete=models.CASCADE, related_name='memberships')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='chama_memberships')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='member')
    joined_at = models.DateTimeField(auto_now_add=True)
    
    # Ensure that a user can only have one membership per chama
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['chama', 'user'], name='unique_chama_membership')
        ]
        
    def __str__(self):
        return f"{self.user.username} - {self.chama.name} ({self.role})"