from django.http import HttpResponse, HttpResponseRedirect
from django.template.loader import get_template
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
from xhtml2pdf import pisa

from .models import Application
from .tasks import process_excel_file

from rest_framework import generics
from product.models import ProductCategory, RawMaterial
from customer.models import Company  

from .serializers import (
    ApplicationSerializer,
    ApplicationStatusSerializer,
    ProductCategorySerializer,
    RawMaterialSerializer,
    CompanySerializer  
)

#  PDF generation
def generate_pdf(request, app_id):
    application = Application.objects.get(id=app_id)
    template = get_template('pdf_report.html')
    html = template.render({'application': application})
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="application_{app_id}_report.pdf"'
    pisa.CreatePDF(html, dest=response)
    return response

#  Excel upload
def upload_excel(request, app_id):
    application = get_object_or_404(Application, id=app_id)
    if request.method == 'POST' and request.FILES.get('excel_file'):
        excel_file = request.FILES['excel_file']
        fs = FileSystemStorage(location='temp_uploads/')
        filename = fs.save(excel_file.name, excel_file)
        file_path = fs.path(filename)
        process_excel_file.delay(application.id, file_path)
        messages.success(request, "Excel file uploaded and is being processed in the background.")
        return HttpResponseRedirect(reverse('admin:application_application_change', args=[app_id]))
    return render(request, 'admin/upload_excel.html', {'application': application})

# REST API views
class ApplicationCreateView(generics.CreateAPIView):
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer

class ApplicationStatusView(generics.RetrieveAPIView):
    queryset = Application.objects.all()
    serializer_class = ApplicationStatusSerializer

class ProductCategoryListView(generics.ListAPIView):
    queryset = ProductCategory.objects.filter(is_active=True)
    serializer_class = ProductCategorySerializer

class RawMaterialListView(generics.ListAPIView):
    queryset = RawMaterial.objects.filter(is_active=True)
    serializer_class = RawMaterialSerializer

# Company List
class CompanyListView(generics.ListAPIView):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
