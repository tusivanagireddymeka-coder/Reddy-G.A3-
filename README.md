# SmartSetu India

SmartSetu India is an academic prototype for transparent, trackable government services. This first slice is a responsive citizen dashboard built with HTML, CSS, and JavaScript. It uses mock data and does not connect to government systems, databases, payment gateways, Aadhaar, DigiLocker, or official APIs.

## Run locally

Install the backend dependencies and initialize the demo database:

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
```

Run the Django application from this folder:

```powershell
python manage.py runserver 8000
```

Then visit `http://localhost:8000` for the API server. The static dashboard can still be opened directly as `index.html`.

## API surface

- `GET /api/services/` lists configurable public services and official fees.
- `GET /api/applications/` lists the demo citizen's applications.
- `POST /api/applications/` creates an application with an SLA deadline.
- `GET /api/applications/<id>/` returns the immutable-style status history.
- `POST /api/applications/<id>/pay/` simulates payment and returns a receipt.
- `POST /api/assistant/` recommends a service from a citizen message.
- `GET /api/transparency/` returns non-sensitive aggregate statistics.
- `GET|POST /api/grievances/` lists or creates structured grievances.

## Prototype interactions

- Use the sidebar to preview citizen workspace areas.
- Select service tiles to start a mock application flow.
- Use Smart Assist to receive a service recommendation.
- Use Track application and Open to preview workflow actions.
- The visible timeline and transparency panel demonstrate SLA visibility, status timestamps, and public aggregate reporting without exposing personal data.

## Planned Django architecture

The production-oriented next phase can add a Django REST Framework backend with modular apps: `accounts`, `departments`, `services`, `applications`, `documents`, `payments`, `workflow`, `notifications`, `grievances`, `audit`, `ai_services`, and `dashboard`. PostgreSQL should be used in deployment, with SQLite only for local development. Approval decisions remain with authorized officers; AI outputs should remain review flags and assistance, never automatic legal decisions.
