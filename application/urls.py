# application/urls.py

from django.urls import path
from .views import (
    # Admin/helper views (used by Django Admin buttons/links)
    generate_pdf,
    upload_excel,

    # API views 
    ApplicationCreateView,
    ApplicationStatusView,
    ProductCategoryListView,
    RawMaterialListView,
    CompanyListView,
)

urlpatterns = [
    # Admin/helper endpoints (used by admin actions/links) 
   
    path('application/<int:app_id>/pdf/', generate_pdf, name='application-pdf'),
    path('application/<int:app_id>/upload-excel/', upload_excel, name='application-upload-excel'),

    # --- Public API endpoints ---
    path('applications/', ApplicationCreateView.as_view(), name='api-create-application'),
    path('applications/<int:pk>/status/', ApplicationStatusView.as_view(), name='api-application-status'),
    path('categories/', ProductCategoryListView.as_view(), name='api-categories'),
    path('raw-materials/', RawMaterialListView.as_view(), name='api-raw-materials'),
    path('companies/', CompanyListView.as_view(), name='api-companies'),
]
