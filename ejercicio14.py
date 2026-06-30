num = []
cantidad = int(input("¿Cuántos números desea ingresar? "))
for i in range(cantidad):
    n = float(input(f"Ingrese el número {i + 1}: "))
    num.append(n)
mayor = num[0]
menor = num[0]
for n in num:
    if n > mayor:
        mayor = n
    if n < menor:
        menor = n
print("Número mayor:", mayor)
print("Número menor:", menor)