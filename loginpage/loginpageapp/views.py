from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RegisterSerializer,LoginSerializer
from .models import Account
from rest_framework_simplejwt.tokens import RefreshToken


class RegisterView(APIView):
    authentication_classes=[]
    permission_classes=[AllowAny]

    def post(self, request):
        serializer=RegisterSerializer(data=request.data)
        if serializer.is_valid():
            account=serializer.save()
            refresh=RefreshToken.for_user(account)
            return Response({"message": "Registered successfully",
                             "access":str(refresh.access_token),
                             "refresh":str(refresh)},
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
                refresh=RefreshToken.for_user(account)
    
                return Response({
                    "message":"Logged In",
                    "username":account.username,
                    "email":account.email,
                    "picture":request.build_absolute_uri(account.picture.url),
                    "dob":str(account.dob),
                    "access":str(refresh.access_token),
                    "refresh":str(refresh),
                },status=status.HTTP_200_OK)
            
            return Response({"message":"Invalid username or password"},
                            status=status.HTTP_400_BAD_REQUEST)
        return Response({"message":"bad request","data":serializer.errors},
                        status=status.HTTP_400_BAD_REQUEST)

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
