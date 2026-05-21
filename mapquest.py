import requests

API_KEY = "Wr0cIQsr2mxsKdXrnMHthRQhfN1TuCRk"

while True:
    origen = input("Ciudad de Origen (q para salir): ")
    if origen.lower() == "q":
        print("Saliendo del programa.")
        break

    destino = input("Ciudad de Destino (q para salir): ")
    if destino.lower() == "q":
        print("Saliendo del programa.")
        break

    url = f"http://www.mapquestapi.com/directions/v2/route?key={API_KEY}&from={origen}&to={destino}&unit=k"

    respuesta = requests.get(url)
    datos = respuesta.json()

    if datos["info"]["statuscode"] == 0:
        ruta = datos["route"]

        distancia_km = float(ruta["distance"])
        tiempo_total = ruta["time"]

        horas = tiempo_total // 3600
        minutos = (tiempo_total % 3600) // 60
        segundos = tiempo_total % 60

        combustible = distancia_km / 12

        print(f"\nDistancia: {distancia_km:.2f} km")
        print(f"Duración: {horas:.2f} horas, {minutos:.2f} minutos, {segundos:.2f} segundos")
        print(f"Combustible estimado: {combustible:.2f} litros")
        print("\nNarrativa del viaje:")

        for tramo in ruta["legs"]:
            for paso in tramo["maneuvers"]:
                print("-", paso["narrative"])
    else:
        print("No fue posible calcular la ruta. Revisa las ciudades ingresadas.")