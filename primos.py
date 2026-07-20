def primos(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 1):
        if n % i == 0:
            return False
    return True

while True:
    num = int(input("Ingrese un numero: "))
    if primos(num):
        print("Es primo")
    else:
        print("No es primo")
    
    res = input("Otro?(si)=s / (no)=otra_tecla :").lower()
    if res != 's':
        break
print("ADIOS")
