from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.exceptions import AuthenticationFailed
from .models import Account

class AccountJWTAuthentication(JWTAuthentication):
    def get_user(self,validated_token):
        try:
            return Account.objects.get(id=validated_token["user_id"])
        except Account.DoesNotExist:
            raise AuthenticationFailed("Account not Found")