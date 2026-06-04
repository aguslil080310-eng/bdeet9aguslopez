def todos_iguales(lista):
    if len(lista) == 0:
        return True


    for elemento in lista:
        if elemento != lista[0]:
            return False


    return True
print(todos_iguales([1, 1, 1, 1]))  
print(todos_iguales([1, 2, 1, 1]))
print(todos_iguales([]))
