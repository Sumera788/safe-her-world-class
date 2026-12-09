# SafeHer — World-Class Women Safety Platform (Django MVP)

A polished, responsive Django project with user accounts, profile, trusted contacts, SOS alert logging, optional GPS capture, incident reporting, safety resources, rule-based safety assistant, fake-call simulation, and an OpenStreetMap explorer page.

## Important safety limitation
This academic/demo MVP stores SOS alerts in its database and can attempt email notifications if SMTP is configured. It does **not** automatically contact police, dispatch responders, or send SMS/WhatsApp. Do not rely on this website as an emergency service. In immediate danger, contact local emergency services or a trusted person directly. Location is captured only after the user grants browser permission.

## Requirements
- Python 3.10+
- pip
- Windows, macOS, or Linux

## Windows setup
1. Extract ZIP and open folder in VS Code.
2. Open terminal:
   ```powershell
   py -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   copy .env.example .env
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
3. Visit `http://127.0.0.1:8000`
4. Admin panel: `http://127.0.0.1:8000/admin`

## macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## SMTP notifications
Set SMTP credentials in `.env` to enable email notifications. The app only reports delivery as successful when Django's email backend confirms sending. In development, without SMTP credentials, alerts are saved but no emails are sent.

## Maps
The map page uses OpenStreetMap / Leaflet via CDN. Internet is needed to load map tiles and the library. Location sharing is user-controlled; no silent tracking.

## Project structure
- `safeher/` project configuration and routing
- `safety/` models, forms, views, admin, tests
- `templates/` responsive pages
- `static/css/` premium purple/lavender theme
- `static/js/` location, map, dark mode and fake-call behavior

## Test
```bash
python manage.py test
```

This is a portfolio/college project foundation, not a certified or production-audited emergency platform. Before deployment, review security settings, privacy policy, storage, rate limits, provider credentials, and incident response.
