# Training Management API

A modular Django REST Framework backend for managing Vendors, Products, Courses, Certifications, and their mappings. All APIs are built using `APIView` only. API documentation is provided via `drf-yasg` (Swagger + ReDoc).

---

## Project Structure

```
training_management/
├── vendor/                        # Master app
├── product/                       # Master app
├── course/                        # Master app
├── certification/                 # Master app
├── vendor_product_mapping/        # Mapping app
├── product_course_mapping/        # Mapping app
├── course_certificate_mapping/    # Mapping app
└── training_management/           # Django project settings & urls
```

Each app contains its own `models.py`, `serializers.py`, `views.py`, `urls.py`, and `admin.py`.

---

## Requirements

- Python 3.10+
- Django 6.0
- djangorestframework
- drf-yasg

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd training_management
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install django djangorestframework drf-yasg
```

### 4. Installed apps (already configured in settings.py)

```python
INSTALLED_APPS = [
    ...
    'rest_framework',
    'drf_yasg',
    'vendor',
    'product',
    'course',
    'certification',
    'vendor_product_mapping',
    'product_course_mapping',
    'course_certificate_mapping',
]
```

### 5. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a superuser (optional, for admin access)

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

---

## API Documentation

| URL | Description |
|-----|-------------|
| `http://127.0.0.1:8000/swagger/` | Swagger UI |
| `http://127.0.0.1:8000/redoc/` | ReDoc UI |
| `http://127.0.0.1:8000/admin/` | Django Admin |

---

## API Endpoints

### Vendors

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/vendors/` | List all vendors |
| POST | `/api/vendors/` | Create a vendor |
| GET | `/api/vendors/<id>/` | Retrieve a vendor |
| PUT | `/api/vendors/<id>/` | Full update a vendor |
| PATCH | `/api/vendors/<id>/` | Partial update a vendor |
| DELETE | `/api/vendors/<id>/` | Delete a vendor |

**Query params:** `?is_active=true`

---

### Products

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/products/` | List all products |
| POST | `/api/products/` | Create a product |
| GET | `/api/products/<id>/` | Retrieve a product |
| PUT | `/api/products/<id>/` | Full update a product |
| PATCH | `/api/products/<id>/` | Partial update a product |
| DELETE | `/api/products/<id>/` | Delete a product |

**Query params:** `?vendor_id=1`, `?is_active=true`

---

### Courses

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/courses/` | List all courses |
| POST | `/api/courses/` | Create a course |
| GET | `/api/courses/<id>/` | Retrieve a course |
| PUT | `/api/courses/<id>/` | Full update a course |
| PATCH | `/api/courses/<id>/` | Partial update a course |
| DELETE | `/api/courses/<id>/` | Delete a course |

**Query params:** `?product_id=2`, `?is_active=true`

---

### Certifications

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/certifications/` | List all certifications |
| POST | `/api/certifications/` | Create a certification |
| GET | `/api/certifications/<id>/` | Retrieve a certification |
| PUT | `/api/certifications/<id>/` | Full update a certification |
| PATCH | `/api/certifications/<id>/` | Partial update a certification |
| DELETE | `/api/certifications/<id>/` | Delete a certification |

**Query params:** `?course_id=3`, `?is_active=true`

---

### Vendor → Product Mappings

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/vendor-product-mappings/` | List all mappings |
| POST | `/api/vendor-product-mappings/` | Create a mapping |
| GET | `/api/vendor-product-mappings/<id>/` | Retrieve a mapping |
| PUT | `/api/vendor-product-mappings/<id>/` | Full update |
| PATCH | `/api/vendor-product-mappings/<id>/` | Partial update |
| DELETE | `/api/vendor-product-mappings/<id>/` | Delete a mapping |

**Query params:** `?vendor_id=1`

---

### Product → Course Mappings

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/product-course-mappings/` | List all mappings |
| POST | `/api/product-course-mappings/` | Create a mapping |
| GET | `/api/product-course-mappings/<id>/` | Retrieve a mapping |
| PUT | `/api/product-course-mappings/<id>/` | Full update |
| PATCH | `/api/product-course-mappings/<id>/` | Partial update |
| DELETE | `/api/product-course-mappings/<id>/` | Delete a mapping |

**Query params:** `?product_id=2`

---

### Course → Certification Mappings

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/course-certification-mappings/` | List all mappings |
| POST | `/api/course-certification-mappings/` | Create a mapping |
| GET | `/api/course-certification-mappings/<id>/` | Retrieve a mapping |
| PUT | `/api/course-certification-mappings/<id>/` | Full update |
| PATCH | `/api/course-certification-mappings/<id>/` | Partial update |
| DELETE | `/api/course-certification-mappings/<id>/` | Delete a mapping |

**Query params:** `?course_id=3`

---

## Sample API Usage

### Create a vendor

```bash
curl -X POST http://127.0.0.1:8000/api/vendors/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Acme Corp", "code": "ACME", "description": "A vendor", "is_active": true}'
```

### Create a product

```bash
curl -X POST http://127.0.0.1:8000/api/products/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Product A", "code": "PROD-A", "description": "First product", "is_active": true}'
```

### Map a vendor to a product

```bash
curl -X POST http://127.0.0.1:8000/api/vendor-product-mappings/ \
  -H "Content-Type: application/json" \
  -d '{"vendor": 1, "product": 1, "primary_mapping": true, "is_active": true}'
```

### Filter products by vendor

```bash
curl http://127.0.0.1:8000/api/products/?vendor_id=1
```

---

## Validation Rules

- `code` must be unique across all records of the same entity type.
- Duplicate mapping pairs (same vendor+product, product+course, course+certification) are rejected.
- Only one `primary_mapping=true` is allowed per parent at each level (e.g. one primary product per vendor).
- All foreign keys must reference existing records.

---

## Running Tests

```bash
python manage.py test
```
