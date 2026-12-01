# WarehouseOS — Backend

WarehouseOS is a Warehouse Management System backend built with **Python, Django and Django REST Framework**. It provides APIs for warehouse locations, pallet operations, shuttle status, occupancy history, authentication and role-based access control.

## Technology Stack

- Python
- Django
- Django REST Framework
- SQLite
- django-cors-headers
- Django Session Authentication

## Project Structure

```text
warehouse-backend/
├── accounts/
│   ├── management/
│   │   └── commands/
│   │       └── seed_demo.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── config/
│   ├── settings.py
│   └── urls.py
├── warehouse/
│   ├── management/
│   │   └── commands/
│   │       ├── seed_warehouse.py
│   │       └── seed_history.py
│   ├── models.py
│   ├── serializers.py
│   ├── services.py
│   └── views.py
├── .env.example
├── manage.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or later
- pip

## Installation

### 1. Navigate to the backend directory

```bash
cd warehouse-backend
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows CMD:

```cmd
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Copy `.env.example` to `.env` and configure the values for your environment.

Django does not automatically load `.env` files in this project. Set the variables in your hosting environment or terminal before starting the application.

Required configuration:

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS`
- `SQLITE_PATH`
- `CORS_ALLOWED_ORIGINS`
- `CSRF_TRUSTED_ORIGINS`

Use a private, randomly generated secret key outside development. Never commit real secrets.

### 6. Run database migrations

```bash
python manage.py migrate
```

### 7. Initialize warehouse data

```bash
python manage.py seed_warehouse
```

This command initializes the 5×5 warehouse grid, including the A1 transfer point.

### 8. Generate occupancy history

```bash
python manage.py seed_history
```

This command creates reproducible sample occupancy history for the seven-day dashboard.

### 9. Create evaluation demo accounts

Set the following environment variables with your own usernames and passwords:

```cmd
set EVAL_ADMIN_USERNAME=demo_admin
set EVAL_ADMIN_PASSWORD=your-private-admin-password

set EVAL_AUDITOR_USERNAME=demo_auditor
set EVAL_AUDITOR_PASSWORD=your-private-auditor-password

set EVAL_TECHNICIAN_USERNAME=demo_technician
set EVAL_TECHNICIAN_PASSWORD=your-private-technician-password
```

Passwords must contain 12–128 characters without whitespace.

Run:

```bash
python manage.py seed_demo
```

This command creates or updates the Admin, Auditor and Technician demo accounts using the supplied environment variables.

### 10. Start the backend

```bash
python manage.py runserver
```

Backend URL:

`http://localhost:8000/`

## Database Configuration

The project uses SQLite by default.

The database path can be configured through `SQLITE_PATH`.

If `SQLITE_PATH` is not supplied, Django uses the default `db.sqlite3` file in the backend project directory.

For persistent deployments, configure `SQLITE_PATH` to point to a persistent writable location.

## User Roles and Permissions

| Role | Permissions |
|---|---|
| Admin | Full system access, including user management |
| Auditor | Read-only warehouse inspection, occupancy statistics and history |
| Technician | Pallet loading and unloading operations |

Permissions are enforced by the backend API.

## API Endpoints

### Authentication

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/auth/csrf/` | Obtain CSRF token |
| POST | `/api/auth/login/` | User login |
| GET | `/api/auth/me/` | Current user details |
| POST | `/api/auth/logout/` | User logout |
| GET | `/api/auth/users/` | List users (Admin) |
| POST | `/api/auth/users/` | Create user (Admin) |
| GET | `/api/auth/users/<id>/` | Retrieve user (Admin) |
| PUT/PATCH | `/api/auth/users/<id>/` | Update user (Admin) |
| DELETE | `/api/auth/users/<id>/` | Delete user (Admin) |

### Warehouse Operations

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/locations/` | List warehouse locations |
| GET | `/api/pallets/` | List pallets |
| GET | `/api/pallets/<id>/` | Retrieve pallet details |
| POST | `/api/load-pallet/` | Load a pallet |
| POST | `/api/unload-pallet/` | Unload a pallet |
| GET | `/api/shuttle/` | Retrieve shuttle status |
| GET | `/api/occupancy-history/` | Retrieve occupancy history |
| GET | `/api/movements/` | Retrieve pallet movement records |
| GET | `/api/current-occupancy/` | Retrieve current occupancy statistics |
| GET | `/api/seven-day-occupancy/` | Retrieve seven-day occupancy statistics |

## Warehouse Layout

The warehouse uses a 5×5 grid:

- 25 total grid positions.
- A1 is the transfer point.
- 24 storage locations.
- One pallet per storage location.
- Pallets are loaded into available storage locations and unloaded back to the A1 transfer point.

## Testing and Validation

Run Django system checks:

```bash
python manage.py check
```

Run backend tests:

```bash
python manage.py test
```

## Security Notes

- Authentication is handled through Django sessions.
- CSRF protection is enabled for session-based requests.
- CORS is configurable through environment variables.
- API permissions enforce user roles.
- Production deployments must use HTTPS, a secure secret key and `DEBUG=False`.
- Never commit `.env`, database files or private credentials.

