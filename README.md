# Smart Waste Segregation and Recycling Optimizer

A Django application for classifying waste, discovering verified recycling partners, listing accepted materials and requesting pickups. This local version combines the marketplace models and workflows from the teammate repository with the trained six-class image model and Smart Waste Segregation and Recycling Optimizer interface already in this checkout.

## Features

- Waste image classification with the local MobileNetV2 model (Glass, Metal, Organic, Other, Paper and Plastic)
- Upload, drag-and-drop and camera capture
- Disposal guidance and optional signed-in classification history
- Customer and recycling partner accounts
- Verified recycler discovery by material and optional browser location
- Partner material catalogs and per-kilogram prices
- Pickup requests, partner scheduling and status tracking
- Customer and partner dashboards
- Django admin for verification and marketplace management

## Run locally (Windows PowerShell)

Python 3.14 is supported by the dependencies in this checkout. From the repository directory:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). The default database is the local `db.sqlite3`; no PostgreSQL setup is needed. The classifier model is loaded the first time an image is analyzed, so the first prediction can take a little longer.

Create an administrator when needed:

```powershell
python manage.py createsuperuser
```

Admin users can mark partner profiles as verified before those partners appear in public search.

## Environment options

- `DJANGO_SECRET_KEY`: override the development key before deployment.
- `DJANGO_DEBUG`: `true` for local development; use `false` for a production deployment.
- `DJANGO_ALLOWED_HOSTS`: comma-separated allowed hosts.
- `DJANGO_SQLITE_PATH`: optionally point SQLite at a different local database file.
- `DB_ENGINE=postgresql`: optionally use PostgreSQL with `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` and `DB_PORT`.

## Repository notes

The teammate repository uses a temporary random classifier and hard-coded PostgreSQL credentials. This checkout uses the trained model stored in `ai_assistant/ml/saved_model/` and defaults to SQLite for a zero-configuration local run. The classifier is a model prediction, not a guarantee of local recycling acceptance; users should follow their recycler’s guidance.
