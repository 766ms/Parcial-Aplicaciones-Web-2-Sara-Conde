#aqui cree la funcion para analizar los numeros 
def nums_analizar(*args, **kwargs):
    mostrar_pares = kwargs.get("mostrar_pares", True)
    mostrar_impares = kwargs.get("mostrar_impares", True)
    #cree una lista para almacenar los numeros que se vayan ingresando por teclado
    pares = []
    impares = []
#este algoritmo es para clasificar los numeros en pares o impares 
    contador = 0
    while contador < len(args):
        numero = args[contador]
        if numero % 2 == 0:
            pares.append(numero)
        else:
            impares.append(numero)
        contador += 1
#aqui mostramos los numeros pares 
    if mostrar_pares and len(pares) > 0:
        pares_str = ", ".join(map(str, pares))
        print(f"Números pares: {pares_str} (Total: {len(pares)})")
    elif mostrar_pares and len(pares) == 0:
        print("Números pares: (Total: 0)")
#aqui mostramos los numeros impares
    if mostrar_impares and len(impares) > 0:
        impares_str = ", ".join(map(str, impares))
        print(f"Números impares: {impares_str} (Total: {len(impares)})")
    elif mostrar_impares and len(impares) == 0:
        print("Números impares: (Total: 0)")
#aqui se ingresan los numeros por teclado
num1 = int(input("Ingrese el primer número: "))
num2 = int(input("Ingrese el segundo número: "))
num3 = int(input("Ingrese el tercer número: "))
#aqui simplifique las variables anteriores a una sola para que asi sea mas facil al final mostrar los numeros por pantalla
allnums = (num1, num2, num3)

print("Escriba 'p' para mostrar los pares")
opcion_pares = input().lower() == "p"
print("Escriba 'i' para mostrar los impares")
opcion_impares = input().lower() == "i"
#aqui llamo a la funcion que cree anteriormente mas arriba para asi mostrar los numeros pares e impares por pantalla
print("Numeros")
nums_analizar(*allnums, mostrar_pares=opcion_pares, mostrar_impares=opcion_impares)







