from django.contrib import admin
from .models import Tb_user,Tb_student,Tb_employer

# Register your models here.
admin.site.register(Tb_user)
admin.site.register(Tb_student)
admin.site.register(Tb_employer)
