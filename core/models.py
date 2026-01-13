from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return (self.name)
    
class Color(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return (self.name)

class Smartphone(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    model_name = models.CharField(max_length=255)
    hdd = models.PositiveIntegerField()
    ram = models.PositiveIntegerField()
    mah = models.PositiveIntegerField()
    camera_mp = models.PositiveIntegerField()
    quantity = models.PositiveIntegerField()
    price = models.PositiveIntegerField()
    color = models.ForeignKey(Color, on_delete=models.CASCADE)

    def __str__(self):
        return f"({self.quantity} шт.) {self.company} {self.model_name} {self.color.name} {self.hdd}GB/{self.ram}GB ({self.price}сом)"