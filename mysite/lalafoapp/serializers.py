from .models import Category,Product
from rest_framework import serializers

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','category_name','category_image']


class ProductSerializers(serializers.ModelSerializer):
    created_date = serializers.DateTimeField[format('%d.%m.%Y/%H:%M:%S')]
    class Meta:
        model = Product
        fields = ['category','product_name','description',
                  'product_type','owner','phone_number','price','product_image','created_date']