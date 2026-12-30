# WebSecHackIT

Eine kleine, absichtlich unsichere Hacking-Challenge-App zum Lernen von Web-Sicherheit.
Jedes Level enthält eine typische Schwachstelle, die man finden und ausnutzen muss, um ins nächste Level zu kommen.

> **Achtung:** Diese App ist mit Absicht verwundbar. Nur lokal oder in einem vertrauenswürdigen Netz betreiben, niemals öffentlich im Internet.

## Level

| Nr. | Level | Thema | Start |
|---|---|---|---|
| 1 | Der Tresor | Client-seitige Passwortprüfung | `/tresor` |
| 2 | Der Roboter | Informationen in der `robots.txt` | `/roboter` |
| 3 | Der Shop | Manipulation versteckter Formularfelder | `/shop` |
| 4 | Der Mitgliederbereich | Base64-kodierte Cookies | `/bereich` |
| 5 | Das Profil | IDOR (Insecure Direct Object Reference) | `/profil?id=7` |
| 6 | Der Admin-Login | SQL-Injection | `/login` |

Die Lösungen werden hier bewusst nicht verraten. Jedes Level enthält einen Hinweis auf der Seite.

**Hilfreiche Werkzeuge:** Browser-Entwicklertools (F12), Seitenquelltext (Strg+U), Adressleiste, ein Base64-Decoder.

## Voraussetzungen

- Python 3.10 oder neuer

## Starten

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
python app.py
```

Dann im Browser öffnen: http://127.0.0.1:5000

## Projektstruktur

```
WebSecHackIT/
├── app.py              # Flask-App mit allen Routen
├── requirements.txt    # Abhängigkeiten (Flask)
├── static/
│   ├── style.css       # Design
│   └── robots.txt      # Teil von Level 2
└── templates/
    ├── base.html       # Gemeinsames Layout
    ├── index.html      # Startseite
    ├── levels/         # Die Level-Seiten (level1.html …)
    └── success/        # Erfolgsseiten mit Erkenntnis (success1.html …)
```

## Technik

- [Python](https://www.python.org/) mit [Flask](https://flask.palletsprojects.com/)
- [Jinja2](https://jinja.palletsprojects.com/) für Templates
- SQLite (im Arbeitsspeicher) für Level 6
