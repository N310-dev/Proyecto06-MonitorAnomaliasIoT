# Rango normal PM2.5: 0.0 a 50.0 ug/m3
lecturas_sensores = [
{"sensor_id": "S_NORTE", "hora": "08:00", "pm25": 22.4},
{"sensor_id": "S_NORTE", "hora": "09:00", "pm25": 28.1},
{"sensor_id": "S_NORTE", "hora": "10:00", "pm25": 185.0},
{"sensor_id": "S_NORTE", "hora": "11:00", "pm25": 31.0},
{"sensor_id": "S_SUR", "hora": "08:00", "pm25": 18.5},
{"sensor_id": "S_SUR", "hora": "09:00", "pm25": -999.0},
{"sensor_id": "S_SUR", "hora": "10:00", "pm25": None},
{"sensor_id": "S_SUR", "hora": "11:00", "pm25": 21.0},
{"sensor_id": "S_CENTRO", "hora": "08:00", "pm25": 42.0},
{"sensor_id": "S_CENTRO", "hora": "09:00", "pm25": 68.5},
{"sensor_id": "S_CENTRO", "hora": "10:00", "pm25": 74.2},
{"sensor_id": "S_CENTRO", "hora": "11:00", "pm25": 48.0}
]

# Función que compara y separa las lecturas correctas de las incorrectas
def separarFallos(lectura_sensores):

    # Creo una lista nueva para meter las lecturas correctas
    lecturas_sensores_correctas = []

    # Comparo para saber que lecturas son correctas o incorrectas, las correctas las meto a la lista nueva
    for lectura in lectura_sensores:
        if lectura["pm25"] != None and lectura["pm25"] != -999.0:
            lecturas_sensores_correctas.append(lectura)

    # Devuelvo la lista con solo las lecturas correctas
    return lecturas_sensores_correctas

# Función que indica el nivel promedio de contaminación de cada zona
def promedioPorZona(lecturas_sensores_correctas):

    # Creo dos diccionarios, uno para dividir cada zona y otro para dividir el promedio de cada una
    zonas = {}
    promedios = {}

    # Analizo las lecturas una por una, si la zona de esa lectura no está en el diccionario de las zonas, se añade (si lo está lo obvia),
    # Y luego va añadiendo a esas zonas el valor de la calidad del aire de cada registro
    for lectura in lecturas_sensores_correctas:
        if lectura["sensor_id"] not in zonas:
            zonas[lectura["sensor_id"]] = []
        zonas[lectura["sensor_id"]].append(lectura["pm25"])

    # Cojo la cada zona y las separo
    for sensor_id in zonas:
        # Le hago la media a cada zona 
        media = sum(zonas[sensor_id]) / len(zonas[sensor_id])
        # Añado la media de cada zona a un diccionario
        promedios[sensor_id] = media

    # Devuelvo el diccionario con cada zona y su media    
    return promedios

# Funcion que detecta a que horas se superó el limite seguro e indica si la alerta fue moderada o crítica
def clasificarAlertas(lecturas_sensores_correctas):

    criticos = []

    for lectura in lecturas_sensores_correctas:
        if lectura["pm25"] > 100.0:
            criticos.append({"hora": lectura["hora"], "lugar": lectura["sensor_id"], "nivel": "crítico"})
        elif lectura["pm25"] > 50.0:
            criticos.append({"hora": lectura["hora"], "lugar": lectura["sensor_id"], "nivel": "moderado"})

    return criticos


if __name__ == "__main__":
    lecturas_limpias = separarFallos(lecturas_sensores)
    print("=== 1. LECTURAS VÁLIDAS ===")
    print(f"Lecturas procesadas correctamente: {len(lecturas_limpias)} de {len(lecturas_sensores)}")
    print()

    # Paso 2: Calcular promedios por zona 
    promedios = promedioPorZona(lecturas_limpias) 
    print("=== 2. PROMEDIOS DE PM2.5 POR ZONA ===")
    for sensor, media in promedios.items(): 
        print(f"• Sensor {sensor}: {media:.2f} µg/m³") 
        print()

    # Paso 3: Clasificar alertas de contaminación 
    alertas = clasificarAlertas(lecturas_limpias) 
    print("=== 3. REPORTES DE ALERTA AMBIENTAL ===") 
    for alerta in alertas: 
        print(f"⚠️ Alerta [{alerta['nivel'].upper()}]: Sensor {alerta['lugar']} a las {alerta['hora']}")