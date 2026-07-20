import math

def mcd(a, b):
    a = abs(a)
    b = abs(b)
    if a == 0 and b == 0:
        return 0
    while b != 0:
        a, b = b, a % b
    return a

while True:
    num1 = int(input("Primer numero: "))
    num2 = int(input("Segundo numero: "))

    res = mcd(num1, num2)
    res_m = math.gcd(num1, num2)

    print(f"MCD funcion: {res}")
    print(f"MCD funcion math: {res_m}")
    print("Los resultados si coinciden" if res == res_m else "Los resultados no coinciden")

    if num1 == 0 and num2 == 0:
        print("Caso especial: ambos numeros son cero")
    else:
        print("Programa finalizado")

    res = input("Otro?(si)=s / (no)=otra_tecla :").lower()
    if res != 's':
        break
print("ADIOS")
