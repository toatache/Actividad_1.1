def palindromo(texto):
    texto = texto.lower()
    limpio = ""
    for caracter in texto:
        if caracter != " ":
            limpio += caracter
    return limpio == limpio [::-1], limpio

while True:
    entrada = input("Ingrese frase o palabra: ")

    res, cad_lim = palindromo(entrada)

    if res:
        print("Es palindromo")
    else:
        print("No es palindromo")
    print("Longitud de la cadena limpia:", len(cad_lim))

    res = input("Otro?(si)=s / (no)=otra_tecla :").lower()
    if res != 's':
        break
print("ADIOS")
