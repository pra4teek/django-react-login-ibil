from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Profile

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,min_length=3)
    picture=serializers.ImageField(required=True)
    dob=serializers.DateField()

    class Meta:
        model=User
        fields=['username','email','password','picture','dob']

    def create(self,validated_data):
        picture=validated_data.pop('picture',None)
        dob=validated_data.pop('dob')
        user=User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        Profile.objects.create(user=user,picture=picture,dob=dob)
        return user