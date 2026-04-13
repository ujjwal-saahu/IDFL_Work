from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import Application, ApplicationProduct, ApplicationSupplier
from product.models import Product
from customer.models import SupplyChainCompany

# Inlines
class ApplicationProductInline(admin.TabularInline):
    model = ApplicationProduct
    extra = 1

class ApplicationSupplierInline(admin.TabularInline):
    model = ApplicationSupplier
    extra = 1

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('company', 'status', 'submitted_at', 'pdf_report_link', 'upload_excel_button')
    list_filter = ('status',)
    inlines = [ApplicationProductInline, ApplicationSupplierInline]

    def upload_excel_button(self, obj):
        url = reverse('application-upload-excel', args=[obj.pk])
        return format_html('<a class="button" href="{}">Upload Excel</a>', url)
    upload_excel_button.short_description = "Upload Excel"

    def pdf_report_link(self, obj):
        url = reverse('application-pdf', args=[obj.id])
        return format_html('<a class="button" href="{}" target="_blank">Download PDF</a>', url)
    pdf_report_link.short_description = "PDF Report"
