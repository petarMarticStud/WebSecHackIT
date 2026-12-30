import base64

from flask import Flask, make_response, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/tresor')
def tresor():
    return render_template('level1.html')

@app.route('/tresor/offen')
def tresor_offen():
    return render_template('success.html')

@app.route('/roboter')
def roboter():
    return render_template('level2.html')

@app.route('/robots.txt')
def robots():
    return app.send_static_file('robots.txt')

@app.route('/admin-geheim')
def admin_geheim():
    return render_template('success2.html')

@app.route('/shop', methods=['GET', 'POST'])
def shop():
    if request.method == 'POST':
        preis = int(request.form.get('preis'))
        if preis <= 10:
            return render_template('success3.html')
        else:
            return render_template('level3.html', error='Nicht genug Geld!')
    return render_template('level3.html')

@app.route('/bereich')
def bereich():
    cookie = request.cookies.get('rolle')
    if cookie is None:
        antwort = make_response(render_template('level4.html', rolle='gast'))
        antwort.set_cookie('rolle', base64.b64encode(b'gast').decode())
        return antwort
    rolle = base64.b64decode(cookie).decode()
    if rolle == 'admin':
        return render_template('success4.html')
    
    return render_template('level4.html', rolle=rolle)

if __name__ == '__main__':
    app.run(debug=True)
