from flask import Flask, render_template, request
import math

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')

#Ejercicio 1, Formulario de Notas
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = None
    estado = None

    if request.method == 'POST':
        try:
            nota1 = int(request.form['nota1'])
            nota2 = int(request.form['nota2'])
            nota3 = int(request.form['nota3'])
            asistencia = int(request.form['asistencia'])

            promedio = (nota1 + nota2 + nota3) / 3


            if promedio >= 40 and asistencia >= 75:
                estado = "APROBADO"
            else:
                estado = "REPROBADO"

        except ValueError:
            estado = "Error de formato. Ingresa solo números enteros."

    return render_template('ejercicio1.html',
                           promedio=f"{promedio:.1f}" if promedio is not None else None,
                           estado=estado)


#Ejercicio 2 Formulario de Nombres.
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    nombre_mayor = None
    cantidad_caracteres = None

    if request.method == 'POST':
        try:
            nombre1 = request.form['nombre1']
            nombre2 = request.form['nombre2']
            nombre3 = request.form['nombre3']

            nombres = [
                (nombre1, len(nombre1)),
                (nombre2, len(nombre2)),
                (nombre3, len(nombre3))
            ]

            nombre_mas_largo, longitud_maxima = max(nombres, key=lambda item: item[1])

            nombre_mayor = nombre_mas_largo
            cantidad_caracteres = longitud_maxima

        except Exception:
            nombre_mayor = "Error al procesar los nombres."

    return render_template('ejercicio2.html',
                           nombre_mayor=nombre_mayor,
                           cantidad_caracteres=cantidad_caracteres)


if __name__ == '__main__':
    app.run(debug=True)