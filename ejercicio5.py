ssdPRODUCTOS = []
# Ciclo para ingresar productos
while True:
    nombre = input("Bienvenido a Miniso top plus Directora Maybelline (escriba 'exit' para dejar de ingresar), ingrese el nombre del producto= ")
    #aqui el ciclo se rompe cuando ingresamos el exit, o sea que usted tiene 
    if nombre.lower() == "exit":
        break
    #creo un input para ingresar el precio
    precio = int(input("Ingrese el precio del producto= "))
    ssdPRODUCTOS.append({"nombre": nombre, "precio": precio})
if len(ssdPRODUCTOS) == 0:
    print("no hay productos registrados")
else:
#aqui buscamos el total de los productos, los mas caros, y los mas baratos
    total = 0
    mas_caro = ssdPRODUCTOS[0]
    mas_barato = ssdPRODUCTOS[0]
    contador = 0  
    while contador < len(ssdPRODUCTOS):
        precio = ssdPRODUCTOS[contador]["precio"]
        total += precio
        if precio > mas_caro["precio"]:
            mas_caro = ssdPRODUCTOS[contador]
        if precio < mas_barato["precio"]:
            mas_barato = ssdPRODUCTOS[contador] 
        contador += 1
    promedio = total / len(ssdPRODUCTOS)
    #mediante el print mostramos los productos que se calcularon mediante el ciclo while e if
    print ("Aqui tiene el reporte de los productos, Directora Maybelline= ")
    print(f"Su total de productos fue= {len(ssdPRODUCTOS)}")
    print(f"Su precio promedio fue= ${promedio:.2f}")
    print(f"El producto mas caro fue= {mas_caro['nombre']} - ${mas_caro['precio']:.2f}")
    print(f"El producto mas barato fue= {mas_barato['nombre']} - ${mas_barato['precio']}")
#algoritmo que ordena los productos de mayor a menor:
    print("Prodtuctos ordenados de mayor precio a menor precio")
    productos_ordenados = ssdPRODUCTOS.copy()
    i = 0
    while i < len(productos_ordenados):
        j = 0
        while j < len(productos_ordenados) - 1 - i:
            if productos_ordenados[j]["precio"] < productos_ordenados[j + 1]["precio"]:
                productos_ordenados[j], productos_ordenados[j + 1] = productos_ordenados[j + 1], productos_ordenados[j]
            j += 1
        i += 1 
    contador = 0
    while contador < len(productos_ordenados):
        print(f"{contador + 1}. {productos_ordenados[contador]['nombre']} - ${productos_ordenados[contador]['precio']:.2f}")
        contador += 1