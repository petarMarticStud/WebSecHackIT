from flask import Flask, render_template, request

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

if __name__ == '__main__':
    app.run(debug=True)
