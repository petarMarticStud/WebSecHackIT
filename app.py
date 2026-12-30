import base64
import sqlite3
from flask import Flask, make_response, render_template, request

app = Flask(__name__)

BENUTZER = {
    1: {'name': 'admin', 'notiz': 'Server-Passwort: hunter2'},
    2: {'name': 'anna', 'notiz': 'Urlaub ab Montag.'},
    3: {'name': 'ben', 'notiz': 'Pizza bestellen nicht vergessen.'},
    4: {'name': 'clara', 'notiz': 'Passwort vergessen... schon wieder.'},
    5: {'name': 'david', 'notiz': 'Wer ist eigentlich Nr. 1?'},
    6: {'name': 'emma', 'notiz': 'Meeting um 10 Uhr.'},
    7: {'name': 'gast', 'notiz': 'Nichts Spannendes hier.'},
}

def datenbank():
    db = sqlite3.connect(':memory:')
    db.execute("CREATE TABLE benutzer (name TEXT, passwort TEXT)")
    db.execute("INSERT INTO benutzer VALUES ('admin', 'x9$kL2!pQ')")
    return db



@app.route('/')
def index():
    return render_template('index.html')

@app.route('/tresor')
def tresor():
    return render_template('levels/level1.html')

@app.route('/tresor/offen')
def tresor_offen():
    return render_template('success/success1.html')

@app.route('/roboter')
def roboter():
    return render_template('levels/level2.html')

@app.route('/robots.txt')
def robots():
    return app.send_static_file('robots.txt')

@app.route('/admin-geheim')
def admin_geheim():
    return render_template('success/success2.html')

@app.route('/shop', methods=['GET', 'POST'])
def shop():
    if request.method == 'POST':
        preis = int(request.form.get('preis'))
        if preis <= 10:
            return render_template('success/success3.html')
        else:
            return render_template('levels/level3.html', error='Nicht genug Geld!')
    return render_template('levels/level3.html')

@app.route('/bereich')
def bereich():
    cookie = request.cookies.get('rolle')
    if cookie is None:
        antwort = make_response(render_template('levels/level4.html', rolle='gast'))
        antwort.set_cookie('rolle', base64.b64encode(b'gast').decode())
        return antwort
    rolle = base64.b64decode(cookie).decode()
    if rolle == 'admin':
        return render_template('success/success4.html')
    return render_template('levels/level4.html', rolle=rolle)

@app.route('/profil')
def profil():
    try:
        benutzer_id = int(request.args.get('id', '7'))
    except ValueError:
        return render_template('levels/level5.html', error='Ungültige ID.')
    benutzer = BENUTZER.get(benutzer_id)
    if benutzer is None:
        return render_template('levels/level5.html', error='Benutzer nicht gefunden.')
    if benutzer_id == 1:
        return render_template('success/success5.html')
    return render_template('levels/level5.html', benutzer=benutzer, benutzer_id=benutzer_id)



@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        name = request.form.get('name')
        passwort = request.form.get('passwort')
        abfrage = f"SELECT * FROM benutzer WHERE name = '{name}' AND passwort = '{passwort}'"
        ergebnis = datenbank().execute(abfrage).fetchone()

        if ergebnis:
            return render_template('success/success6.html')
        return render_template('levels/level6.html', error='Login fehlgeschlagen.', abfrage=abfrage)
    
    return render_template('levels/level6.html')


if __name__ == '__main__':
    app.run(debug=True)
