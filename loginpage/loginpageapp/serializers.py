from rest_framework import serializers
from .models import Account
from django.contrib.auth.hashers import make_password

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,min_length=3)

    class Meta:
        model=Account
        fields=['username','email','password','picture','dob']

    def create(self,validated_data):
        password=validated_data.pop('password')
        account=Account(
            username=validated_data["username"],
            email=validated_data["email"],
            picture=validated_data["picture"],
            dob=validated_data["dob"]
        )
        account.set_password(password)
        account.save()
        return account

class LoginSerializer(serializers.Serializer):
    username=serializers.CharField()
    password=serializers.CharField(write_only=True)

