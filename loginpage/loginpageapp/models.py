from django.db import models
from django.contrib.auth.hashers import make_password,check_password

class Account(models.Model):
    username=models.CharField(max_length=100,unique=True)
    email=models.EmailField()
    password=models.CharField(max_length=130)
    picture=models.ImageField(upload_to="profiles/")
    dob=models.DateField()
    created_at=models.DateField(auto_now_add=True)
    is_authenticated=True

    def set_password(self,original_password):
        self.password=make_password(original_password)

    def check_password(self,original_password):
        return check_password(original_password,self.password)

    