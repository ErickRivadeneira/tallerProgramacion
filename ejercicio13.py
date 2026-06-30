nums = []
cantidad = int(input("¿Cuántos números desea ingresar? "))
for i in range(cantidad):
    n = float(input(f"Ingrese el número {i + 1}: "))
    nums.append(n)
suma = 0
for n in nums:
    suma += n

print("La suma es:", suma)