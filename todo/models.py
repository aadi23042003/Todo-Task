from django.db import models


class LoginInfo(models.Model):
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=200) 
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username

class Todo(models.Model):
    login=models.ForeignKey(LoginInfo,on_delete=models.CASCADE,null=True,blank=True)
    srno=models.AutoField(primary_key=True,auto_created=True)
    title=models.TextField(null=True)
    date=models.DateTimeField(auto_now_add=True,null=True,blank=True)
    status=models.CharField(max_length=20)
    
