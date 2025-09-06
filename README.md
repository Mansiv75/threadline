# Threadline - Multi-Tenant Document Management System

A comprehensive Django-based system for document management, vector embeddings, and intelligent search with multi-tenant support.

## Features

### Multi-Tenant Architecture
- **Organization**: Top-level tenant isolation
- **Team**: Sub-organizations within organizations
- **User**: Extended user model with organization and team associations

### Document Management
- **Document**: Store document metadata (title, source_url, hash, uploaded_at)
- **DocumentChunk**: Split documents into searchable text chunks with ordering

### Vector Embeddings
- **Embedding**: Store vector embeddings for document chunks with model tracking
- Support for multiple embedding models and dimensions

### Ingestion Pipeline
- **IngestionJob**: Track document processing jobs with status, logs, and metadata
- Support for various job types: document upload, URL crawl, API sync, bulk import

### Query & Alert System
- **SavedQuery**: Store and schedule search queries with vector representations
- **Alert**: Generate alerts when documents match saved queries above threshold

### Audit & Compliance
- **AuditLog**: Comprehensive audit trail for all system actions
- Track actor, action, target, metadata, and timestamps

## Quick Start

### Prerequisites
- Python 3.8+
- Django 5.2+
- PostgreSQL (for production) or SQLite (for development)

### Installation

1. **Clone and navigate to the project:**
   ```bash
   cd backend
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser:**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start development server:**
   ```bash
   python manage.py runserver
   ```

7. **Access admin interface:**
   - URL: http://127.0.0.1:8000/admin/
   - Login with your superuser credentials

## Database Configuration

### Development (SQLite)
The project is currently configured to use SQLite for development. No additional setup required.

### Production (PostgreSQL with pgvector)
For production use with vector search capabilities:

1. **Install PostgreSQL and pgvector extension:**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install postgresql postgresql-contrib
   sudo -u postgres psql -c "CREATE EXTENSION vector;"
   
   # macOS with Homebrew
   brew install postgresql
   brew services start postgresql
   ```

2. **Create database:**
   ```sql
   CREATE DATABASE threadline;
   CREATE USER threadline_user WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE threadline TO threadline_user;
   ```

3. **Update settings.py:**
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'threadline',
           'USER': 'threadline_user',
           'PASSWORD': 'your_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

## Model Overview

### Organizations App
- `Organization`: Multi-tenant organization with slug and metadata
- `Team`: Teams within organizations for user grouping
- `User`: Extended user model with organization/team associations

### Documents App
- `Document`: Document metadata with hash-based deduplication
- `DocumentChunk`: Text chunks with ordering and character positions

### Embeddings App
- `Embedding`: Vector embeddings linked to document chunks with model tracking

### Ingestion App
- `IngestionJob`: Job tracking with status, logs, and progress metrics

### Queries App
- `SavedQuery`: Saved queries with scheduling and vector representations
- `Alert`: Alerts generated from query matches with severity levels

### Audit App
- `AuditLog`: Comprehensive audit trail with generic foreign keys

## API Endpoints

The system includes Django REST Framework integration. API endpoints will be available at:
- `/api/` - Main API root
- `/api/organizations/` - Organization management
- `/api/documents/` - Document operations
- `/api/embeddings/` - Vector search
- `/api/queries/` - Saved queries and alerts
- `/api/audit/` - Audit log access

## Admin Interface

Access the Django admin at `/admin/` to:
- Manage organizations and teams
- Upload and process documents
- View embeddings and search results
- Monitor ingestion jobs
- Configure saved queries and alerts
- Review audit logs

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Code Style
The project follows Django best practices and PEP 8 standards.

## Production Deployment

1. Set `DEBUG = False` in settings
2. Configure proper database credentials
3. Set up static file serving
4. Configure email settings for alerts
5. Set up Redis for caching (optional)
6. Configure logging

## License

This project is licensed under the MIT License.
