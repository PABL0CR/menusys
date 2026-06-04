from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from users.models import User

#Crear parte de usuarios en admin, es necesario importar UserAdmin y User
# Register your models here. 
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    pass