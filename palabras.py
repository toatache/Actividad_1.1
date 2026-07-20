def main():
    cont = 0
    while True:
        entrada = input("Ingrese palabra o numero(espacio salir): ")
        if entrada == " ":
            break
        else:
            if entrada.isdigit():
                entrada = str(entrada)
            print(entrada.upper())
            cont += 1
    print("Programa terminado")
    print("Contador de palabras: ", cont)
main()
        
