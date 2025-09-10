from django.db import models

# Create your models here.
class Countries(models.Model):
    name = models.CharField(max_length=100)
    abrev = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now=True)

class Departments(models.Model):
    name = models.CharField(max_length=100)
    abrev = models.CharField(max_length=100)
    id_coutry = models.ForeignKey(Countries, on_delete=models.CASCADE, db_column='id_coutry')
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(auto_now=True)

class Cities(models.Model):
    id_department = models.ForeignKey(Departments, on_delete=models.CASCADE, db_column='id_department')
    name = models.CharField(max_length=100)
    abrev = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now=True)

class Users(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    mobile_phone = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    password = models.TextField(max_length=100)
    id_city = models.ForeignKey(Cities, on_delete=models.CASCADE, db_column='id_city')



    

