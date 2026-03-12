# Sirena Beauty Studio

Nail salon website for **Sirena Beauty Studio** in Washington Heights, NYC.  
Built with Django 5.2, deployed on Render. Booking powered by Clover.

## Quick Start (Local)

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py add_demo_data   # optional seed data
python manage.py runserver
```

Set `DJANGO_DEBUG=True` in your environment or a `.env` file.

## Deploy to Render

| Setting | Value |
|---------|-------|
| Build command | `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate` |
| Start command | `gunicorn myproject.wsgi:application` |

Required env vars — see `env.example` for the full list:

- `DJANGO_SECRET_KEY`
- `DJANGO_ENV=production` / `DJANGO_PRODUCTION=true`
- `DJANGO_ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com`
- `DJANGO_DOMAIN=yourdomain.com`
- `DATABASE_URL` (Render Postgres)
- Email config (`EMAIL_HOST`, `EMAIL_PORT`, etc.)

## Project Structure

```
myproject/
├── manage.py
├── Procfile
├── requirements.txt
├── myproject/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── salon/              # Main app
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   ├── admin.py
│   ├── templates/salon/
│   └── static/salon/
└── static/             # Project-level static files
    └── robots.txt
```
