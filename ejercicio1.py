#se le pide a la persona que ingrese el numero, nota= este debe ser un num entero positivo.
while True:
    y=int(input("ingrese un num entero positivo= "))
    if y > 0:
        break
    else:
        print ("ingresa un num correcto")

#esta es la variable de las tablas que se van calculando y mostrando
tabla_show= 1

#con un ciclo while, vamos a calcular las tablas generadas (el maximo será determinado por y)
while tabla_show <= y:
    print(f"La tabla del {tabla_show} es=")
    multiplicador = 1
    while multiplicador <= y:
        respuesta = tabla_show * multiplicador
        print(f"{tabla_show} * {multiplicador} = {respuesta}")
        multiplicador += 1
    tabla_show += 1

#aqui se muestra mediante un print cual fue la tabla mas larga que se genero y dicha tabla
print(f"La tabla más larga generada fue la del {y}")