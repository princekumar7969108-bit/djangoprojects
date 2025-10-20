from django.db import models
from django.contrib.auth.models import AbstractUser
import random
# Create your models here.
class CustomUser(AbstractUser):
    phone=models.IntegerField(null=True)
    role=models.CharField(max_length=30)
    gender = models.CharField(max_length=20)
    is_verified=models.BooleanField(default=False) #to check whethwr user account is verified or not
    otp=models.CharField(max_length=10,null=True) #store otp in backend table(CustomUser)

    def generate_otp(self):
        otp=str(random.randint(1000,9999)) +str(self.id)
        self.otp=otp
        self.save()
