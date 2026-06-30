can = []

while True:
    print("\n--- MENÚ CANCIONES ---")
    print("1. Ver canciones")
    print("2. Agregar canción")
    print("3. Buscar canción")
    print("4. Salir")

    op = input("Seleccione una opción: ")

    if op == "1":
        if len(can) == 0:
            print("No hay canciones registradas.")
        else:
            print("\nCanciones favoritas:")
            for cancion in can:
                print("-", cancion)

    elif op== "2":
        nueva = input("Ingrese el nombre de la canción: ")
        can.append(nueva)
        print("Canción agregada.")

    elif op == "3":
        buscar = input("Ingrese la canción a buscar: ")

        if buscar in can:
            print("La canción está en la lista.")
        else:
            print("La canción no está registrada.")

    elif op == "4":
        print("Chao :d")
        break

    else:
        print("Opción no válida.")