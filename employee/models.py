from django.db import models

class Employee(models.Model):

    name = models.CharField(max_length=100)

    employee_id = models.CharField(max_length=20,unique=True)

    department = models.CharField(max_length=100)

    designations = models.CharField(max_length=100)

    salary = models.IntegerField()

    class Meta:

        verbose_name = 'Employee'

        verbose_name_plural = 'Employees'

    def __str__(self):

        return self.name