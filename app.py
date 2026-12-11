from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/instalaciones')
def instalaciones():
    return render_template('instalaciones.html')

@app.route('/limpieza')
def limpieza():
    return render_template('limpieza.html')

@app.route('/respeto')
def respeto():
    return render_template('respeto.html')

@app.route('/participacion')
def participacion():
    return render_template('participacion.html')

@app.route('/compromiso')
def compromiso():
    return render_template('compromiso.html')

if __name__ == '__main__':
    app.run(debug=True)