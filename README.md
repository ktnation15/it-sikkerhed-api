# IT-sikkerhed API

Dette er et simpelt REST API til håndtering af IT-sikkerheds tips og sårbarheder.

## Installation

1. Opret en virtuel omgivelse:
   ```bash
   python -m venv venv
   ```

2. Aktiver venv:
   - Linux/macOS: `source venv/bin/activate`
   - Windows: `venv\Scripts\activate`

3. Installer afhængigheder:
   ```bash
   pip install -r requirements.txt
   ```

## Kørsel af serveren

Start serveren med uvicorn:
```bash
uvicorn app.main:app --reload
```

## Dokumentation

Når serveren kører, kan du finde den interaktive API dokumentation her:
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
