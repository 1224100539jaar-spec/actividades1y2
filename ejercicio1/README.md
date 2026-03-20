# Ejercicio 1 – API de Promedio

API REST con Flask que calcula el promedio de calificaciones de un estudiante.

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

### POST /promedio

Calcula el promedio de un conjunto de calificaciones.

**URL:** `http://127.0.0.1:5000/promedio`  
**Método:** `POST`  
**Content-Type:** `application/json`

#### Body (JSON)

| Campo          | Tipo    | Descripción                          |
|----------------|---------|--------------------------------------|
| nombre         | string  | Nombre del estudiante                |
| calificaciones | array   | Lista de calificaciones numéricas    |

#### Ejemplo de petición

```json
{
  "nombre": "Ana García",
  "calificaciones": [8, 9, 7.5, 10, 6]
}
```

#### Ejemplo de respuesta exitosa (200)

```json
{
  "estudiante": "Ana García",
  "calificaciones": [8, 9, 7.5, 10, 6],
  "total_calificaciones": 5,
  "promedio": 8.1,
  "estado": "Aprobado"
}
```

#### Ejemplo de respuesta con error (400)

```json
{
  "error": "El campo 'calificaciones' es requerido"
}
```

---

## Prueba con curl

```bash
curl -X POST http://127.0.0.1:5000/promedio \
  -H "Content-Type: application/json" \
  -d '{"nombre": "Ana García", "calificaciones": [8, 9, 7.5, 10, 6]}'
```

## Reglas de negocio

- El promedio se redondea a **2 decimales**.
- Si el promedio es **>= 6**, el estado es `"Aprobado"`, de lo contrario `"Reprobado"`.
- La lista de calificaciones debe tener **al menos un valor numérico**.
