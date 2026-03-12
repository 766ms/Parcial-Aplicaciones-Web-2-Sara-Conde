#creacion del ciclo while, para pedir el saldo inicial
while True:
    try:
        print("Bienvenida profesora Maybelline a cajeros miniso, recuerde que para cerrar la sesion debe presionar 0")
        saldo = int(input("Ingrese el saldo inicial= "))
        if saldo < 0:
            print("has tenido un error, el saldo no puede ser -")
            continue
        break
    except ValueError:
        print("ingrese un numero valido")
#este es el ciclo que nos permitira ingresar montos por teclado para luego retirarlos
while True:
    try:
        monto = int(input("Ingrese el monto a retirar= "))
        if monto < 0:
            print("has tenido un error, el monto no puede ser - ")
            continue
        #si presionas el 0 finalizará el ciclo (o sea se cerrará la sesion)
        if monto == 0:
            print(f"Gracias por usar nuestros cajeros, los mejores de Cartagena, bendiciones profesora Maybelline, su saldo final es= ${saldo}")
            break 
        #aqui validamos si el monto es mayor que el saldo
        if monto > saldo:
            print("Error: Fondos insuficientes.")
            continue     
        #se muestra el mensaje de retiro exitoso cuando el monto es menor que el saldo
        saldo -= monto
        print(f"Retiro exitoso. Saldo restante: ${saldo}")
        
    except ValueError:
        print("Error: Debe ingresar un número válido.")