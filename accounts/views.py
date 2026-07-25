
from rest_framework import generics, permissions

from .serializers import UserSerializer
from .models import CustomUser
# from .serializers import RegisterSerializer


class RegisterView(generics.ListCreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer
    permission_classes = (permissions.AllowAny,)