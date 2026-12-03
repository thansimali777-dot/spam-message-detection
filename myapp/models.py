from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class user_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    age=models.CharField(max_length=100)
    phoneno=models.CharField(max_length=100)


class spam_msg_table(models.Model):
    USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
    msg=models.CharField(max_length=2000)
    result=models.CharField(max_length=100)


