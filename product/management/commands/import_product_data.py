import os
import pandas as pd
from django.conf import settings
from django.core.management.base import BaseCommand
from product.models import ProductCategory, RawMaterial

class Command(BaseCommand):
    help = 'Import product categories and raw materials from Excel files.'

    def handle(self, *args, **kwargs):
        # Resolve full file paths using BASE_DIR
        cat_path = os.path.join(settings.BASE_DIR, '..', 'data_files', 'product_category.xlsx')
        raw_path = os.path.join(settings.BASE_DIR, '..', 'data_files', 'raw_material.xlsx')

        # Normalize paths (important for Windows)
        cat_path = os.path.normpath(cat_path)
        raw_path = os.path.normpath(raw_path)

        # Import Product Categories
        try:
            cat_df = pd.read_excel(cat_path)
            for _, row in cat_df.iterrows():
                name = str(row.get('name')).strip()
                if name:
                    ProductCategory.objects.get_or_create(name=name)
            self.stdout.write(self.style.SUCCESS('Product Categories imported successfully.'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Failed to import Product Categories: {e}'))

        # Import Raw Materials
        try:
            raw_df = pd.read_excel(raw_path)
            for _, row in raw_df.iterrows():
                name = str(row.get('name')).strip()
                if name:
                    RawMaterial.objects.get_or_create(name=name)
            self.stdout.write(self.style.SUCCESS('Raw Materials imported successfully.'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Failed to import Raw Materials: {e}'))
