from django.db import models
from django.db.models import ImageField
from django.db.models.fields import TextField, BooleanField, DecimalField
from phonenumber_field.modelfields import PhoneNumberField

class Category(models.Model):
    category_name=models.CharField(max_length=32,unique=True)
    category_image = models.ImageField(upload_to='category_image/')

    def __str__(self):
        return self.category_name


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    product_name  = models.CharField(max_length=32)
    description = TextField(null=True , blank=True)
    product_type = BooleanField(default=False)
    owner = models.CharField(max_length=32)
    phone_number = PhoneNumberField(region='KG')
    price = DecimalField(max_digits=7 , decimal_places=2)
    product_image = models.ImageField(upload_to='product_image')
    created_date = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f'{self.category}: {self.product_name}'
