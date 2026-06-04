def contar_vocales(oracion):
    vocales = {
        "a": 0,
        "e": 0,
        "i": 0,
        "o": 0,
        "u": 0
    }


    for caracter in oracion.lower():
        if caracter in vocales:
            vocales[caracter] += 1


    return vocales
oracion = "wenas, ¿cómo estás?"
resultado = contar_vocales(oracion)
print(resultado)