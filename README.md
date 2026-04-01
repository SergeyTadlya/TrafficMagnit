# TrafficMagnit — Exchange Rate API

A REST API for tracking exchange rates based on Monobank data. A Celery task automatically updates the rates every 5 minutes.

## Start project

**Must be installed Docker:**

1. Create a `config/.env` file based on the `config/example.env` example
```bash
#  ------------------   Django environment   ------------------
SECRET_KEY=django-insecure-rr37i9uxwmv$-1s#_auyyd2ykjd_w&s$jzx)9or528w0ct2+9g
DEBUG=True
CSRF_TRUSTED_ORIGINS=[http://localhost/]

# -------------------------------- Django Rest Framework settings --------------------------------
SPECTACULAR_SCHEMA_TITLE=TrafficMagnit
SPECTACULAR_SCHEMA_DESCRIPTION=TrafficMagnit API
ACCESS_TOKEN_LIFETIME=60
REFRESH_TOKEN_LIFETIME=30
SLIDING_TOKEN_LIFETIME=60
SLIDING_TOKEN_REFRESH_LIFETIME=30

#  ------------------   Database settings   ------------------
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=postgres
POSTGRES_HOST=database
POSTGRES_PORT=5432

#  ------------------   Celery   ------------------
CELERY_BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/0
```
2. Run:
```bash
docker-compose up -d --build
```

!Note: Migrations are automatically applied during the build, but if necessary, you can apply them manually.
```bash
docker exec traffic_magnit_server python manage.py migrate
```

Home page `http://localhost`
Admin panel page `http://localhost/admin/`
Swagger UI: `http://localhost/api/v1/docs/`

---

## API

### Currencies — `/exchange_rate/currencies/`

| Method | URL | Desciption                                                                       |
|--------|-----|----------------------------------------------------------------------------------|
| GET    | `/exchange_rate/currencies/` | List of currencies with current exchange rates                                   |
| POST   | `/exchange_rate/currencies/` | Create a new currency (you can mark it as a tracking currency right away)        |
| PATCH  | `/exchange_rate/currencies/{id}/` | Update currency (including enabling/disabling monitoring via `is_tracked` field) |

**Filters for GET:**
- `name` — filter by сurrency name
- `is_tracked` — filter for retrieving tracked currencies (`true` / `false`)

### Exchange Rate History — `/exchange_rate/history/`

| Method | URL | Desciption |
|-------|-----|------|
| GET | `/exchange_rate/history/` | List of all exchange rates that have been created |

**Filters:**
- `currency_a` — filter by сurrency A name
- `currency_b` — filter by сurrency B name
- `date_from` — the range FROM which the rates will be obtained, format `YYYY-MM-DD_HH:MM`
- `date_to` — the range TO which the rates will be obtained, format  `YYYY-MM-DD_HH:MM`
- `is_current` — only current rates (`true` / `false`)

**Example:**
```
GET /exchange_rate/history/?currency_a=EUR&date_from=2026-04-01_17:00&date_to=2026-04-01_18:00
```

---

## Custom command

Export all currencies with their current exchange rates to a CSV file

```bash
docker exec traffic_magnit_server python manage.py export_csv
```
The file is saved in `media/exchange_rates_<unix_time>.csv`.
