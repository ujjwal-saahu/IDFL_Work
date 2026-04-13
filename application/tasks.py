from celery import shared_task
from .models import Application, ApplicationProduct, ApplicationSupplier
from product.models import Product
from customer.models import SupplyChainCompany
import openpyxl


@shared_task
def process_excel_file(application_id, file_path):
    application = Application.objects.get(id=application_id)
    wb = openpyxl.load_workbook(file_path)
    sheet = wb.active

    for row in sheet.iter_rows(min_row=2, values_only=True):
        product_name, supplier_name = row[:2]

        product = Product.objects.filter(name=product_name).first()
        supplier, _ = SupplyChainCompany.objects.get_or_create(name=supplier_name)

        if product:
            ApplicationProduct.objects.create(application=application, product=product)
            ApplicationSupplier.objects.create(application=application, supplier=supplier)

    # Use a valid status from Application.STATUS_CHOICES
    application.status = 'reviewed'
    application.save()