from django.db import models
from customer.models import Company, SupplyChainCompany
from product.models import Product

class Application(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('reviewed', 'Reviewed'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    submitted_at = models.DateTimeField(auto_now_add=True)
    excel_file = models.FileField(upload_to='uploads/', blank=True, null=True)


    def __str__(self):
        return f"{self.company.name} - {self.status}"

class ApplicationProduct(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='application_products')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    approved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.product.name} - {'Approved' if self.approved else 'Not Approved'}"

class ApplicationSupplier(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='application_suppliers')
    supplier = models.ForeignKey(SupplyChainCompany, on_delete=models.CASCADE)
    approved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.supplier.name} - {'Approved' if self.approved else 'Not Approved'}"
