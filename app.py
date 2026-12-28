from flask import Flask, render_template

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

if __name__ == '__main__':
    app.run(debug=True)
