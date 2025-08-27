from django.db import models

# Create your models here.
class Location(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    country = models.CharField(max_length=100)
    price = models.IntegerField()
    image = models.ImageField(upload_to='images/')
    image1 = models.ImageField(upload_to='images/', null=True, blank=True)
    image2 = models.ImageField(upload_to='images/', null=True, blank=True)
    image3 = models.ImageField(upload_to='images/', null=True, blank=True)
    def __str__(self):
        return f'Назва-{self.name}|Країна-{self.country}'