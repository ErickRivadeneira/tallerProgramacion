n=5
while 3==3:
    op=int(input("Ingrese un numero: "))
    if n==op:
        print("Adivinaste el número :D ")
    elif n>op:
        print("El numero es mayor")
        break
    elif n<op:
        print("El numero es menor")
        break