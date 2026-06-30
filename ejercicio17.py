lista1 = []
lista2 = []

cantidad1 = int(input("Cantidad de elementos de la primera lista: "))

for i in range(cantidad1):
    lista1.append(input("Elemento: "))

cantidad2 = int(input("Cantidad de elementos de la segunda lista: "))

for i in range(cantidad2):
    lista2.append(input("Elemento: "))

comunes = []

for elemento in lista1:
    if elemento in lista2 and elemento not in comunes:
        comunes.append(elemento)

print("Elementos comunes:", comunes)