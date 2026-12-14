from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RegisterSerializer,LoginSerializer
from .models import Account
from rest_framework_simplejwt.tokens import RefreshToken
from .tokens import create_session, refresh_session, delete_session
import jwt

class RegisterView(APIView):
    authentication_classes=[]
    permission_classes=[AllowAny]

    def post(self, request):
        serializer=RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Registered successfully"},
                            status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
class LoginView(APIView):
    authentication_classes=[]
    permission_classes=[AllowAny]

    def post(self,request):
        serializer=LoginSerializer(data=request.data)

        if serializer.is_valid():
            username=serializer.validated_data["username"]
            password=serializer.validated_data["password"]

            account=Account.objects.filter(username=username).first()

            if account is not None and account.check_password(password):
                uid=create_session(account.id)
                response = Response({
                    "message": "Logged In",
                    "uid":uid,
                    "username": account.username,
                    "email": account.email,
                    "picture": request.build_absolute_uri(account.picture.url),
                    "dob": str(account.dob),
                }, status=status.HTTP_200_OK)
                return response
            
            return Response({"message":"Invalid username or password"},
                            status=status.HTTP_400_BAD_REQUEST)
        return Response({"message":"bad request","data":serializer.errors},
                        status=status.HTTP_400_BAD_REQUEST)
    
class RefreshView(APIView):
    authentication_classes=[]
    permission_classes=[AllowAny]

    def post(self, request):
        uid=request.data.get("uid")
        if not uid or not refresh_session(uid):
            return Response({"message":"Session expired"},
                            status=status.HTTP_401_UNAUTHORIZED)
        return Response({"message":"Refreshed"})
    
class LogoutView(APIView):
    authentication_classes=[]
    permission_classes=[AllowAny]

    def post(self, request):
       uid=request.data.get("uid")
       if uid:
        delete_session(uid)
        response=Response(
            {
                "message": "Logged Out"
            })
        return response

class ProfileView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self,request):
        account=request.user
        return Response({
            "username":account.username,
            "email":account.email,
            "picture":request.build_absolute_uri(account.picture.url),
            "dob":str(account.dob),
        })
