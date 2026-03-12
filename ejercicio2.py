total_con_iva = 0
contador = 0
#aqui cree la funcion para calcular el impuesto 
def calcular_impuesto(valor, impuesto=19):
    #variables para el calculo del impuesto
    valor_impuesto = valor * (impuesto / 100)
    preciofinal = valor + valor_impuesto
    return preciofinal

#aqui se piden los 3 precios para ingresarlos
precio1= input("Ingrese el primer precio= ")
precio2= input ("Ingrese el segundo precio= ")
precio3= input ("Ingrese el tercer precio= ")
#cree una variable llamada precios en la cual meti las variables de precio1, precio2, precio3 para que todas estas 3 estuvieran dentro de una sola
precios=precio1, precio2, precio3

while contador < len(precios):
    precio = int(precios[contador])
    valor_final = calcular_impuesto(precio)
    total_con_iva += valor_final
    print(f"Precio con impuesto: ${valor_final:}")
    contador += 1
#mediante el print, aqui se muestra el PRECIO FINAL
print(f"Total con impuesto de los 3 productos= ${total_con_iva}")