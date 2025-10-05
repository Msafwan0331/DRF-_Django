from django.db import models

# Create your models here.
class students(models.Model):
    name=models.CharField( max_length=50)
    school=models.CharField( max_length=50)
    def __str__(self):
        return self.name
