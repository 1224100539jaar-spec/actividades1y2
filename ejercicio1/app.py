from flask import Flask, request, jsonify

from flask import Flask, request, jsonify

app = Flask(__name__)

# Ruta principal (para evitar error 404 en el navegador)
@app.route("/")
def inicio():
    return "API de promedio funcionando . Usa el endpoint /promedio con método POST."

# Endpoint para calcular promedio
@app.route("/promedio", methods=["GET", "POST"])
def calcular_promedio():

    # Mensaje si entran desde navegador (GET)
    if request.method == "GET":
        return "Este endpoint usa POST. Envía JSON con nombre y calificaciones."

    datos = request.get_json()

    # Validar que se recibió JSON
    if not datos:
        return jsonify({"error": "No se recibieron datos en formato JSON"}), 400

    # Validar campos requeridos
    if "nombre" not in datos:
        return jsonify({"error": "El campo 'nombre' es requerido"}), 400

    if "calificaciones" not in datos:
        return jsonify({"error": "El campo 'calificaciones' es requerido"}), 400

    nombre = datos["nombre"]
    calificaciones = datos["calificaciones"]

    # Validar que calificaciones sea una lista no vacía
    if not isinstance(calificaciones, list) or len(calificaciones) == 0:
        return jsonify({
            "error": "El campo 'calificaciones' debe ser una lista con al menos un valor"
        }), 400

    # Validar que todos los valores sean numéricos
    for c in calificaciones:
        if not isinstance(c, (int, float)):
            return jsonify({
                "error": f"El valor '{c}' no es un número válido"
            }), 400

    # Calcular el promedio
    promedio = sum(calificaciones) / len(calificaciones)
    promedio_redondeado = round(promedio, 2)

    # Determinar estado
    estado = "Aprobado" if promedio_redondeado >= 6 else "Reprobado"

    return jsonify({
        "estudiante": nombre,
        "calificaciones": calificaciones,
        "total_calificaciones": len(calificaciones),
        "promedio": promedio_redondeado,
        "estado": estado
    }), 200


if __name__ == "__main__":
    app.run(debug=True)