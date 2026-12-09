from flask import Flask, render_template

from modelo.conexion import conexionbd

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', titulo='Inicio', mensaje='Bienvenido a mi website de UDL-ICO!')

@app.route('/servicios')
def servicios():
    return render_template('servicios.html', titulo='Servicios', mensaje='Bienvenido a la página de servicios de UDL-ICO!')

@app.route('/contacto')
def contacto():
    return render_template('contacto.html', titulo='Contacto', mensaje='Bienvenido a la página de contacto de UDL-ICO!')

@app.route('/productos')
def productos():
    return render_template('productos.html', titulo='Productos', mensaje='Bienvenido a la página de productos de UDL-ICO!')

@app.route('/conectar_bd', methods=['POST'])
def conectar_bd():
    if conexionbd().conectar():
        return render_template('index.html', titulo='Home',
                           mensaje='Bienvenido a la página de inicio')
    else:
        return render_template('errorbd.html', titulo='Error',
                           mensaje='No se pudo conectar a la base de datos')

if __name__ == '__main__':
    app.run(debug=True,port=5050,host="0.0.0.0")