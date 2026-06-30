m = ["Luna", "Max", "Rocky"]

while True:
    print("\n--- REFUGIO DE MASCOTAS ---")
    print("1. Ver mascotas disponibles")
    print("2. Agregar mascota")
    print("3. Adoptar mascota")
    print("4. Salir")

    op = input("Seleccione una opción: ")

    if op == "1":
        if len(m) == 0:
            print("No hay mascotas disponibles.")
        else:
            print("\nMascotas disponibles:")
            for mascota in m:
                print("-", mascota)

    elif op == "2":
        nueva = input("Nombre de la mascota: ")
        m.append(nueva)
        print("Mascota agregada.")

    elif op == "3":
        adoptar = input("Nombre de la mascota a adoptar: ")

        if adoptar in m:
            m.remove(adoptar)
            print("¡Mascota adoptada!")
        else:
            print("Esa mascota no está disponible.")

    elif op == "4":
        print("Programa finalizado.")
        break

    else:
        print("Opción no válida.")