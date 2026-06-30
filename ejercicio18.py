ingredientes = ["Queso", "Jamón", "Pepperoni"]

while True:
    print("\n--- MENÚ PIZZA ---")
    print("1. Ver ingredientes")
    print("2. Agregar ingrediente")
    print("3. Quitar ingrediente")
    print("4. Salir")

    op = input("Seleccione una opción: ")

    if op == "1":
        print("\nIngredientes:")
        for ingrediente in ingredientes:
            print("-", ingrediente)

    elif op == "2":
        nuevo = input("Ingrese el ingrediente: ")
        ingredientes.append(nuevo)
        print("Ingrediente agregado.")

    elif op == "3":
        quitar = input("Ingrediente a eliminar: ")

        if quitar in ingredientes:
            ingredientes.remove(quitar)
            print("Ingrediente eliminado.")
        else:
            print("No existe ese ingrediente.")

    elif op == "4":
        print("Programa finalizado.")
        break

    else:
        print("Opción no válida.")