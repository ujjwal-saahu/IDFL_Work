from django.db import models

class ProductCategory(models.Model):
    name = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class RawMaterial(models.Model):
    name = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=255)
    product_category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)
    raw_materials = models.ManyToManyField(RawMaterial)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
