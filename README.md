# Sistema de Monitoreo de Calidad del Aire (PM2.5)

Un programa en Python desarrollado para procesar datos de sensores de calidad del aire distribuidos en distintas zonas urbanas.

---

## 1. Descripción del Proyecto

El monitoreo de partículas es fundamental para evaluar la salud ambiental de las ciudades. Los sensores digitales suelen registrar fallos eléctricos o lecturas nulas que pueden distorsionar los cálculos matemáticos si no se filtran previamente.

Este proyecto implementa una solución estructurada en Python estándar (sin requerir bibliotecas externas como Pandas) para:
- **Filtrar datos corruptos o erróneos** generados por fallos en los dispositivos de medición.
- **Agrupar y promediar la contaminación** en cada zona urbana específica.
- **Clasificar y reportar alertas ambientales** según la severidad del nivel de concentración de PM2.5.

---

## 2. Estructura de Datos de Entrada

Las mediciones del sistema se representan como una lista de diccionarios, donde cada registro contiene la clave del sensor, la hora de la toma y la lectura numérica de PM2.5:

```python
lecturas_sensores = [
    {"sensor_id": "S_NORTE", "hora": "08:00", "pm25": 22.4},
    {"sensor_id": "S_NORTE", "hora": "09:00", "pm25": 28.1},
    {"sensor_id": "S_NORTE", "hora": "10:00", "pm25": 185.0},
    {"sensor_id": "S_SUR",   "hora": "09:00", "pm25": -999.0}, # Lectura corrupta
    {"sensor_id": "S_SUR",   "hora": "10:00", "pm25": None}    # Lectura ausente
]
```

---

## 3. Umbrales de Calidad del Aire y Reglas de Negocio

El sistema aplica los siguientes criterios para la validación y clasificación de las mediciones:

| Categoría | Condición / Rango PM2.5 | Acción del Sistema |
| :--- | :--- | :--- |
| **Fallo de Hardware** | `pm25 == None` o `pm25 == -999.0` | Se descarta de los cálculos para no alterar las medias. |
| **Nivel Seguro / Normal** | `0.0 <= pm25 <= 50.0` | Se incluye en el cálculo del promedio de zona. |
| **Alerta Moderada** | `50.0 < pm25 <= 100.0` | Se registra en la lista de alertas con nivel `moderado`. |
| **Alerta Crítica** | `pm25 > 100.0` | Se registra en la lista de alertas con nivel `crítico`. |

---

## 4. Arquitectura de Funciones

### `separarFallos(lectura_sensores)`
Recorre la lista de datos crudos y filtra todos los registros que contengan valores nulos (`None`) o códigos de error de hardware (`-999.0`). Retorna una lista limpia que contiene únicamente registros válidos.

### `promedioPorZona(lecturas_sensores_correctas)`
1. Organiza las lecturas en un diccionario de listas agrupadas por la clave `sensor_id`. 
2. Calcula la media aritmética de PM2.5 para cada zona utilizando la suma de los valores dividida entre la cantidad de registros (`len`). 
3. Retorna un diccionario con los promedios calculados por sensor.

### `clasificarAlertas(lecturas_sensores_correctas)`
1. Analiza las lecturas válidas e identifica los momentos y lugares en que se superó el límite seguro de `50.0 µg/m³`. 
2. Distingue entre alertas moderadas y críticas, retornando una lista de diccionarios con la hora, la ubicación y el nivel de gravedad.

---

## 5. Ejemplo de Uso e Integración

Para ejecutar el pipeline completo sobre el conjunto de datos de prueba:

```python
# Cargar datos crudos
lecturas_limpias = separarFallos(lecturas_sensores)

# Calcular promedios por zona
promedios = promedioPorZona(lecturas_limpias)

# Clasificar alertas ambientales
alertas = clasificarAlertas(lecturas_limpias)

# Imprimir resultados
print("=== PROMEDIOS DE PM2.5 POR ZONA ===")
for sensor, media in promedios.items():
    print(f"• Sensor {sensor}: {media:.2f} µg/m³")

print("\n=== REPORTES DE ALERTA ===")
for alerta in alertas:
    print(f"⚠️ Alerta [{alerta['nivel'].upper()}]: Sensor {alerta['lugar']} a las {alerta['hora']}")
```

### Salida Esperada en Consola

```text
=== PROMEDIOS DE PM2.5 POR ZONA ===
• Sensor S_NORTE: 66.65 µg/m³
• Sensor S_SUR: 19.75 µg/m³
• Sensor S_CENTRO: 58.18 µg/m³

=== REPORTES DE ALERTA ===
⚠️ Alerta [CRÍTICO]: Sensor S_NORTE a las 10:00
⚠️ Alerta [MODERADO]: Sensor S_CENTRO a las 09:00
⚠️ Alerta [MODERADO]: Sensor S_CENTRO a las 10:00
```

---

## 6. Requisitos de Entorno

- **Python**: Versión 3.6 o superior.
- **Dependencias**: Ninguna. Utiliza únicamente estructuras nativas de Python (`lists`, `dictionaries`, `loops`, `conditionals`).
