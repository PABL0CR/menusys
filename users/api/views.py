# Instaladas
from rest_framework.viewsets import ModelViewSet   #
from rest_framework.permissions import IsAdminUser # Crear administradores
from users.api.serializers import UserSerializer
from django.contrib.auth.hashers import make_password

#Importaciones personales
from users.models import User # Modelo del usuario

class UserApiViewSet(ModelViewSet):
    permission_classes = [IsAdminUser]   #Permisos para el admim
    serializer_class = UserSerializer             #Como nos devuelven los datos
    queryset = User.objects.all()        #A que modelo tenemos que atacar





 