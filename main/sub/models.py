from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class customer_register_table(models.Model):
    Full_Name=models.CharField(max_length=100)
    E_mail=models.EmailField()
    Phone_number=models.CharField(max_length=15)
    password=models.CharField(max_length=100)
    con_password=models.CharField(max_length=100)

    def _str_(self):
        return self.full_name