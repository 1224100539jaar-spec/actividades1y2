from flask import Flask, request, jsonify

app = Flask(__name__)

ESCALAS_VALIDAS = ["celsius", "fahrenheit"]


def celsius_a_fahrenheit(valor):
    """Convierte grados Celsius a Fahrenheit."""
    return (valor * 9 / 5) + 32


def fahrenheit_a_celsius(valor):
    """Convierte grados Fahrenheit a Celsius."""
    return (valor - 32) * 5 / 9


@app.route("/convertir-temperatura", methods=["POST"])
def convertir_temperatura():
    datos = request.get_json()

    # Validar que se recibió JSON
    if not datos:
        return jsonify({"error": "No se recibieron datos en formato JSON"}), 400

    # Validar campos requeridos
    if "valor" not in datos:
        return jsonify({"error": "El campo 'valor' es requerido"}), 400

    if "escala_origen" not in datos:
        return jsonify({"error": "El campo 'escala_origen' es requerido"}), 400

    valor = datos["valor"]
    escala_origen = datos["escala_origen"].lower().strip()

    # Validar que el valor sea numérico
    if not isinstance(valor, (int, float)):
        return jsonify({"error": "El campo 'valor' debe ser un número"}), 400

    # Validar que la escala sea válida
    if escala_origen not in ESCALAS_VALIDAS:
        return jsonify({
            "error": f"Escala '{escala_origen}' no válida. Use 'celsius' o 'fahrenheit'"
        }), 400

    # Aplicar la conversión correspondiente
    if escala_origen == "celsius":
        resultado = celsius_a_fahrenheit(valor)
        escala_destino = "fahrenheit"
        formula = f"({valor} × 9/5) + 32"
    else:
        resultado = fahrenheit_a_celsius(valor)
        escala_destino = "celsius"
        formula = f"({valor} - 32) × 5/9"

    return jsonify({
        "valor_original": valor,
        "escala_origen": escala_origen,
        "valor_convertido": round(resultado, 2),
        "escala_destino": escala_destino,
        "formula_aplicada": formula
    }), 200


if __name__ == "__main__":
    app.run(debug=True)
