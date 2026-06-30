lista = []

cantidad = int(input("Cuantos numeros desea ingresar: "))

for i in range(cantidad):
    elemento = input(f"Elemento {i + 1}: ")
    lista.append(elemento)

sin_duplicados = []

for elemento in lista:
    if elemento not in sin_duplicados:
        sin_duplicados.append(elemento)

print("Lista sin duplicados:", sin_duplicados)