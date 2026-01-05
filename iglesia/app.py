# app.py

from flask import Flask, render_template

# Creamos una instancia de la aplicación Flask
# Flask sabrá buscar la carpeta 'templates' y 'static'
app = Flask(__name__)

# Definimos la ruta de inicio ('/')
@app.route('/')
def inicio():
    # render_template busca 'index.html' en la carpeta 'templates'
    # y lo envía al navegador.
    return render_template('index.html')

# Puedes añadir más rutas si tienes más páginas (ej. /acerca)
# @app.route('/acerca')
# def acerca_de():
#     return render_template('acerca.html')


# Punto de entrada para ejecutar el servidor
if __name__ == '__main__':
    # Habilitamos el modo de depuración para recargar automáticamente
    app.run(debug=True)