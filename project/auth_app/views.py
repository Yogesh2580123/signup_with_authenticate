from django.shortcuts import render
from rest_framework.generics import CreateAPIView
from .serializers import RegisterSerializer, LoginSerializer
from .models import User
from rest_framework.views import APIView
from django.contrib.auth import authenticate, logout
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated
from rest_framework.authtoken.models import Token
from rest_framework import status

class RegisterAPIView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

class LoginAPIView(APIView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            register_user = RegisterSerializer(user)
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'user': register_user.data
            })
        else:
            return Response({'error': 'Invalid credentials'}, status=401)
from rest_framework_simplejwt.tokens import RefreshToken, TokenError

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        refresh_token = request.data.get("refresh")
        if not refresh_token:
            return Response({"detail": "Refresh token required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            token = RefreshToken(refresh_token)
            token.blacklist()   # this makes the refresh token unusable
        except TokenError:
            return Response({"detail": "Invalid or expired token"}, status=status.HTTP_400_BAD_REQUEST)

        return Response({"success": "Logged out"}, status=status.HTTP_200_OK)
    
class Dashoboardview(APIView):  
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        register_user = RegisterSerializer(user)
        return Response({"message": "welcome to my dashboard", 'user': register_user.data})
