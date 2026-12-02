from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RegisterSerializer
from .models import Profile

class RegisterView(APIView):
    authentication_classes=[]
    permission_classes=[AllowAny]

    def post(self, request):
        serializer=RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Registered successfully"},
                            status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
class LoginView(APIView):
    authentication_classes=[]
    permission_classes=[AllowAny]

    def post(self,request):
        user=authenticate(
            username=request.data.get("username"),
            password=request.data.get("password"),
        )

        if user is None:
            return Response({"error":"Invalid username or password"},
                            status=status.HTTP_401_UNAUTHORIZED)
        login(request,user)

        picture_url=None

        profile=Profile.objects.filter(user=user).first()
        if profile and profile.picture:
            picture_url=request.build_absolute_uri(profile.picture.url) 
        return Response({
            "message":"Logged In",
            "username":user.username,
            "email":user.email,
            "picture":picture_url,
            "dob":str(profile.dob) if profile else None,
        })

class LogoutView(APIView):
    def post(self,request):
        logout(request)
        return Response({"message":"Logged Out"})

