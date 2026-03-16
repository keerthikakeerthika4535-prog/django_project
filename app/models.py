from django.db import models

# Create your models here.
class Product(models.Model):
    name= models.CharField(max_length=100)
    price=models.DecimalField(default=0, decimal_places=2 , max_digits=6)
    description=models.CharField(max_length=250, default='', blank=True , null=True) # if we don't need to type a description, we dont have to. 
    image=models.ImageField(upload_to='uploads/product/')
    #add sale stuff
    is_sale = models.BooleanField(default=False) #not on sale
    sale_price = models.DecimalField(default=0, decimal_places=2 , max_digits=6)
    def __str__(self):
        return self.name
