import jwt
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

from .models import Account
from .tokens import get_session, decode_jwt


class AccessTokenAuthentication(BaseAuthentication):
    def authenticate_header(self, request):
        return "Bearer"

    def authenticate(self, request):
        header = request.headers.get("Authorization", "")
        if not header.startswith("Bearer "):
            return None

        uid = header[7:]
        session = get_session(uid)                    
        if session is None:
            raise AuthenticationFailed("Session not found")

        try:
            data = decode_jwt(session["access"], "access")
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed("Token Expired")
        except jwt.PyJWTError:
            raise AuthenticationFailed("Invalid token")

        account = Account.objects.filter(id=data["account_id"]).first()
        if account is None:
            raise AuthenticationFailed("Account not found")
        return (account, None)