from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class UserProfiles(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE , related_name='profile')
    telegram_id = models.CharField(max_length=50, unique=True, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_picture',blank=True,null=True)
    bio = models.TextField('Biografia',max_length='500',blank=True)
    bith_date = models.DateField('Fecha de nacimiento',null=True,blank=True)
    
    
    def __str__(self):
        return self.user.username
    
