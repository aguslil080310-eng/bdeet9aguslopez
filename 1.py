def mayores_que(x, valores):
    c = 0


    for i in valores:
        if i > x:
            c = c + 1


    return c


resultado = mayores_que(5, [2, 8, 10, 3, 7])


print(resultado)
