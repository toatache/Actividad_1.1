def remplazar(texto, viejo, nuevo):
    if len(viejo) != 1 or len(nuevo) != 1:
        return texto, 0
    resultado = ""
    cont = 0
    for letra in texto:
        if letra == viejo:
            resultado += nuevo
            cont += 1
        else:
            resultado += letra
    return resultado, cont

while True:
    entrada = input("Cadena: ")
    car_v = input("Caracter a remplazar: ")
    car_n = input("Caracter nuevo: ")

    if len(car_v) != 1 or len(car_n) != 1:
        print("Debe ingresar un solo caracter")
    else:
        texto, num = remplazar(entrada, car_v, car_n)
        texto_m = entrada.replace(car_v, car_n)
        print("Manual: ", texto, " | Remplazos: ", num)
        print("Con replace:", texto_m)
        if texto == texto_m:
            print("Correcto")

    res = input("Otro?(si)=s / (no)=otra_tecla :").lower()
    if res != 's':
        break
print("ADIOS")
