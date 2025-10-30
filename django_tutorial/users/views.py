from django.shortcuts import render
from rest_framework.generics import CreateAPIView
from .models import User
# from django.contrib.auth.models import User
from .serializers import UserSerializer
# Create your views here.

class UserRegistrationView(CreateAPIView):
    permission_classes=[]
    queryset=User.objects.all()
    serializer_class=UserSerializer