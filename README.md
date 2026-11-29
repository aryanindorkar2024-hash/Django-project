# Wanderly — Django Mini Project

**Student:** Sumama Najmi  
**Project type:** Django multi-page travel discovery website

## Objective
Build a connected, multi-page Django website with reusable templates, working navigation, responsive styling, and server-validated account forms.

## Theme and pages
Wanderly is an original travel discovery brand. It is an educational project and is not affiliated with any travel company.

- `/` — Home and featured journeys
- `/destinations/` — Destination listing
- `/journey/` — Itinerary detail for Jodhpur
- `/about/` — Brand story and values
- `/login/` — Django authentication login
- `/signup/` — Account registration with password confirmation and validation

All pages share `trips/templates/trips/base.html` for the header, navigation, message display, and footer. Navigation uses named Django URLs. Login, account creation, and logout use POST forms with CSRF protection. Passwords are hashed by Django; registration checks uniqueness and Django's password validators.

## Technologies
Python, Django, SQLite, Django templates, HTML, CSS, Google Fonts, and Unsplash-hosted illustrative photos.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. User accounts are stored in the local SQLite database. The sample price and itinerary content are illustrative. Google Fonts and the photos require an internet connection.

## Structure
- `manage.py` — Django command-line entry point
- `wanderly/` — Django project settings and routing
- `trips/` — app views, named routes, templates, static CSS

## Before deployment
Set a private `DJANGO_SECRET_KEY`, set `DJANGO_DEBUG=0`, configure `DJANGO_ALLOWED_HOSTS`, and serve static files with a production web server. The included development secret is for local coursework only.
