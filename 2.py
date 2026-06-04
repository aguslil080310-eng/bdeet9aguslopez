cantidad = int(input("¿Cuántos datos ingresará? "))


datos = []


for i in range(cantidad):
    dato = float(input(f"Ingrese el dato {i+1}: "))
    datos.append(dato)


promedio = sum(datos) / len(datos)


mayores = 0
for dato in datos:
    if dato > promedio:
        mayores += 1


print("Cantidad de datos mayores que el promedio:", mayores)