# EMS Backend (Django + DRF + JWT)

Implements the Machine Test backend:
- Auth: Register, Login (JWT), Refresh, Change Password, Profile
- Dynamic Form Builder: CRUD with fields JSON
- Employees: CRUD with dynamic data (JSON), filtering by dynamic labels via query params
- CORS enabled for React
- Pagination enabled

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser

python manage.py runserver 0.0.0.0:8000
```

## API

### Auth
- `POST /api/auth/register/` {username,email,first_name,last_name,password,password2}
- `POST /api/auth/login/` {username,password} => returns access/refresh
- `POST /api/auth/token/refresh/` {refresh}
- `POST /api/auth/change-password/` {old_password,new_password} (Bearer)
- `GET /api/auth/profile/` (Bearer)

### Forms
- `GET /api/forms/` (Bearer)
- `POST /api/forms/` (Bearer) body:
```json
{
  "name": "Employee Basic",
  "description": "Demo structure",
  "fields": [
    {"label": "Name", "type": "text", "required": true},
    {"label": "Age", "type": "number"},
    {"label": "Join Date", "type": "date"}
  ]
}
```
- `PUT/PATCH /api/forms/{id}/`
- `DELETE /api/forms/{id}/`

### Employees
- `GET /api/employees/?form_id=1&Name=Alice&Age=30` (Bearer)  — dynamic filters by field labels
- `POST /api/employees/` (Bearer) body:
```json
{
  "form": 1,
  "data": {
    "Name": "Alice",
    "Age": 28,
    "Join Date": "2025-08-01"
  }
}
```
- `PUT/PATCH /api/employees/{id}/`
- `DELETE /api/employees/{id}/`

## Notes
- Designed for React/Axios usage (no Django form actions).
- Uses SQLite for simplicity.
