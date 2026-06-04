def contar_letras(oracion):
    diccionario = {}


    for caracter in oracion.lower():
        if caracter != " ":
            if caracter in diccionario:
                diccionario[caracter] += 1
            else:
                diccionario[caracter] = 1


    return diccionario
oracion = input("Ingrese una oración: ")
resultado = contar_letras(oracion)
print(resultado)
