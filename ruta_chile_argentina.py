import requests

API_KEY = "ef6df741-eec3-40e6-af4b-dd85b6562a57"

def obtener_coordenadas(ciudad):
    """Obtiene latitud y longitud de una ciudad usando el Geocoding API de GraphHopper"""
    url = "https://graphhopper.com/api/1/geocode"
    params = {
        "q": ciudad,
        "limit": 1,
        "key": API_KEY
    }
    respuesta = requests.get(url, params=params)
    datos = respuesta.json()

    if datos.get("hits"):
        lat = datos["hits"][0]["point"]["lat"]
        lng = datos["hits"][0]["point"]["lng"]
        nombre = datos["hits"][0].get("name", ciudad)
        pais = datos["hits"][0].get("country", "")
        return lat, lng, nombre, pais
    else:
        return None, None, None, None


def calcular_ruta(origen_lat, origen_lng, destino_lat, destino_lng, medio_transporte):
    """Calcula la ruta entre dos puntos usando el Routing API de GraphHopper"""
    url = "https://graphhopper.com/api/1/route"
    params = {
        "point": [f"{origen_lat},{origen_lng}", f"{destino_lat},{destino_lng}"],
        "vehicle": medio_transporte,
        "locale": "es",
        "instructions": True,
        "key": API_KEY
    }
    respuesta = requests.get(url, params=params)
    return respuesta.json()


def elegir_transporte():
    """Permite al usuario elegir el medio de transporte"""
    opciones = {
        "1": "car",
        "2": "bike",
        "3": "foot"
    }
    print("\nSeleccione el medio de transporte:")
    print("1. Automóvil (car)")
    print("2. Bicicleta (bike)")
    print("3. A pie (foot)")

    opcion = input("Ingrese una opción (1-3): ")
    return opciones.get(opcion, "car")  # Por defecto: car


def mostrar_narrativa(datos_ruta):
    """Muestra la narrativa (instrucciones) del viaje"""
    print("\n--- Narrativa del viaje ---")
    instrucciones = datos_ruta["paths"][0].get("instructions", [])
    for i, paso in enumerate(instrucciones, start=1):
        print(f"{i}. {paso['text']}")


def main():
    print("=== Calculadora de Rutas: Chile - Argentina ===")
    print("(Ingrese 's' en cualquier momento para salir)\n")

    while True:
        ciudad_origen = input("Ciudad de Origen: ")
        if ciudad_origen.lower() == "s":
            print("Saliendo del programa...")
            break

        ciudad_destino = input("Ciudad de Destino: ")
        if ciudad_destino.lower() == "s":
            print("Saliendo del programa...")
            break

        # Obtener coordenadas de ambas ciudades
        lat_origen, lng_origen, nombre_origen, pais_origen = obtener_coordenadas(ciudad_origen)
        lat_destino, lng_destino, nombre_destino, pais_destino = obtener_coordenadas(ciudad_destino)

        if lat_origen is None or lat_destino is None:
            print("No se pudo encontrar una o ambas ciudades. Intente nuevamente.\n")
            continue

        print(f"\nOrigen encontrado: {nombre_origen}, {pais_origen}")
        print(f"Destino encontrado: {nombre_destino}, {pais_destino}")

        # Elegir medio de transporte
        medio_transporte = elegir_transporte()

        # Calcular la ruta
        datos_ruta = calcular_ruta(lat_origen, lng_origen, lat_destino, lng_destino, medio_transporte)

        if "paths" not in datos_ruta or len(datos_ruta["paths"]) == 0:
            print("No se pudo calcular la ruta con el medio de transporte seleccionado.\n")
            continue

        # Extraer distancia y duración
        distancia_metros = datos_ruta["paths"][0]["distance"]
        distancia_km = distancia_metros / 1000
        distancia_millas = distancia_km * 0.621371

        tiempo_ms = datos_ruta["paths"][0]["time"]
        horas = tiempo_ms / (1000 * 60 * 60)

        print("\n--- Resultado del viaje ---")
        print(f"Distancia: {distancia_km:.2f} km")
        print(f"Distancia: {distancia_millas:.2f} millas")
        print(f"Duración estimada: {horas:.2f} horas")

        # Mostrar narrativa
        mostrar_narrativa(datos_ruta)

        print("\n" + "=" * 50 + "\n")


if __name__ == "__main__":
    main()