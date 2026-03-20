# Ejercicio 2 – API Conversor de Temperaturas

API REST con Flask que convierte temperaturas entre escalas Celsius y Fahrenheit.

## Instalación

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
python app.py
```

El servidor correrá en: `http://127.0.0.1:5000`

---

## Endpoint

### POST /convertir-temperatura

Convierte un valor de temperatura de una escala a otra.

**URL:** `http://127.0.0.1:5000/convertir-temperatura`  
**Método:** `POST`  
**Content-Type:** `application/json`

#### Body (JSON)

| Campo         | Tipo           | Descripción                                      |
|---------------|----------------|--------------------------------------------------|
| valor         | number         | Temperatura a convertir                          |
| escala_origen | string         | Escala de origen: `"celsius"` o `"fahrenheit"`   |

#### Fórmulas aplicadas

| Conversión              | Fórmula                  |
|-------------------------|--------------------------|
| Celsius → Fahrenheit    | `(°C × 9/5) + 32`        |
| Fahrenheit → Celsius    | `(°F - 32) × 5/9`        |

---

## Ejemplos

### Celsius a Fahrenheit

**Petición:**
```json
{
  "valor": 100,
  "escala_origen": "celsius"
}
```

**Respuesta (200):**
```json
{
  "valor_original": 100,
  "escala_origen": "celsius",
  "valor_convertido": 212.0,
  "escala_destino": "fahrenheit",
  "formula_aplicada": "(100 × 9/5) + 32"
}
```

---

### Fahrenheit a Celsius

**Petición:**
```json
{
  "valor": 32,
  "escala_origen": "fahrenheit"
}
```

**Respuesta (200):**
```json
{
  "valor_original": 32,
  "escala_origen": "fahrenheit",
  "valor_convertido": 0.0,
  "escala_destino": "celsius",
  "formula_aplicada": "(32 - 32) × 5/9"
}
```

---

### Error por escala inválida (400)

```json
{
  "error": "Escala 'kelvin' no válida. Use 'celsius' o 'fahrenheit'"
}
```

---

## Prueba con curl

```bash
# Celsius a Fahrenheit
curl -X POST http://127.0.0.1:5000/convertir-temperatura \
  -H "Content-Type: application/json" \
  -d '{"valor": 37, "escala_origen": "celsius"}'

# Fahrenheit a Celsius
curl -X POST http://127.0.0.1:5000/convertir-temperatura \
  -H "Content-Type: application/json" \
  -d '{"valor": 98.6, "escala_origen": "fahrenheit"}'
```
