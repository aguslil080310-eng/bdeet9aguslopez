def todos_distintos(lista):
    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            if lista[i] == lista[j]:
                return False


    return True
lista1 = [1, 2, 3, 4, 5]
print(todos_distintos(lista1))  
lista2 = [1, 2, 3, 4, 1]
print(todos_distintos(lista2))  
