#### Installation

1. Virtual Environment
python -m venv venv
venv\Scripts\activate  

2. Install Dependencies
pip install -r requirements.txt

3. Database Setup
python manage.py makemigrations
python manage.py migrate

4. Create Superuser
python manage.py createsuperuser
Running the Application

Step 1: Start Redis (for Celery)
### Check if Redis is already running:
docker ps
### If not:
docker run -d -p 6379:6379 redis

Step 2: Start Celery Worker
In a separate terminal:
venv\Scripts\activate
celery -A project worker --loglevel=info

Step 3: Start Django Server
python manage.py runserver 8081

### Access Points
Django Admin: http://localhost:8081/admin/

Swagger Docs: http://localhost:8081/api/docs/

### API Authentication
1. Get Token

http /POST /api/token/
{
  "username": "admin",
  "password": "admin"
}

2. Use in Requests
Authorization: Bearer <access_token>

### Workflow -----------

### Via Admin----------------------------------------------
Create companies, suppliers, and products.

Start a new application for a company.

Upload an Excel form — processing will run in the background.

Review items, approve/reject, and generate PDF.

### Via API ------------------------------------------------
Authenticate and get token.

POST /api/applications/ to create an application.

GET /api/applications/{id}/status/ to check progress.

Use /api/categories/, /api/raw-materials/, /api/companies/ to fetch data.

### Technologies Used-----------------------------------------
Django & Django REST Framework

SQLite (default, switchable to other DBs)

Celery & Redis

Swagger UI via drf-yasg

xhtml2pdf for PDF generation

pandas & openpyxl for Excel handling

