from django.db import models
from django.conf import settings
from django.db import models

class Artisan(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    location = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Product(models.Model):
    artisan = models.ForeignKey(Artisan, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class GalleryImage(models.Model):
    artisan = models.ForeignKey(Artisan, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='gallery_images')

    def __str__(self):
        return f"Image of {self.artisan.name}"

class Order(models.Model):
    artisan = models.ForeignKey(Artisan, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    customer = models.CharField(max_length=100)
    status = models.CharField(max_length=50)
    def __str__(self):
        return f"Order by {self.customer}"
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    def __str__(self):
        return self.name
class Cart(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
