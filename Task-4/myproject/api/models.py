from django.db import models

# Create your models here.
class department(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50,unique=True)

    def __str__(self):
        return self.name

class employee(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    baseSalary = models.IntegerField()
    department = models.ForeignKey(department, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class leaveApplication(models.Model):
    id = models.AutoField(primary_key=True)
    employee = models.ForeignKey(employee, on_delete=models.CASCADE)
    month = models.IntegerField()
    year = models.IntegerField()
    leave = models.TextField()

    def __str__(self):
        return self.leave