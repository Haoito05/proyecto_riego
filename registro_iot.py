archivo = open("sensores.txt", "a")
while True:
    nuevo_sensor = input("Ingrese el nombre del sensor IoT(o escriba 'salir'): ")
    if nuevo_sensor == "salir":
        print("Registro finalizado.")
        break
    archivo.write(nuevo_sensor + "\n")
archivo.close()