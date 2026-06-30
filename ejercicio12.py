t = input("Ingrese un texto: ")
v = "aeiouAEIOU"
cont = 0
for l in t:
    if l in v:
        cont += 1
print("Cantidad de vocales:", cont)