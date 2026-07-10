# Django authentication backend

Working username/password signup, login, logout, and a protected dashboard. Accounts are stored in SQLite locally; switch `DATABASES` to a managed PostgreSQL database for a persistent production deployment.

## Run locally

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/signup/` to create an account.

## Deploy

The included `render.yaml` supports Render's Blueprint deployment. Before deploying elsewhere, set `SECRET_KEY`, `DJANGO_DEBUG=False`, `ALLOWED_HOSTS`, and `CSRF_TRUSTED_ORIGINS` in the host's environment settings. Run `python manage.py migrate` during deploy and start with `gunicorn config.wsgi:application`.
