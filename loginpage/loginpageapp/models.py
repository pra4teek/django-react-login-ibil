from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    picture=models.ImageField(upload_to="profiles/",blank=False,null=False)
    dob=models.DateField()
# Create your models here.
