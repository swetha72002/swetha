from django.db import models

# Create your models here.
class register(models.Model):
    name = models.CharField(max_length=30)
    phone = models.IntegerField()
    email = models.EmailField()
    username = models.CharField(max_length=30,unique=True)
    password = models.CharField(max_length=20)
    purpose = models.CharField(max_length=10)

    def __str__(self):
        return self.name

class login(models.Model):
    username = models.CharField(max_length=30)
    password = models.CharField(max_length=20)
    status = models.IntegerField()

    def __str__(self):
        return self.username

#teacher uploads and courses
class tdocs(models.Model):
    name = models.CharField(max_length=30)
    username = models.CharField(max_length=30)
    photo = models.FileField()
    cv = models.FileField()
    quali = models.FileField()
    action = models.CharField(max_length=50)

    def __str__(self):
        return self.username

class sdocs(models.Model):
    name = models.CharField(max_length=30)
    username = models.CharField(max_length=30)
    photo = models.FileField()
    quali = models.FileField()
    action = models.CharField(max_length=50)

    def __str__(self):
        return self.username


