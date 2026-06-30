lista = []

cantidad = int(input("Ingrese los elementos: "))

for i in range(cantidad):
    elemento = input(f"Elemento {i + 1}: ")
    lista.append(elemento)

invertida = []

for i in range(len(lista) - 1, -1, -1):
    invertida.append(lista[i])

print("Lista invertida:", invertida)