#Contaor para el while
Counter = 0

#Ingreso de datos
print("¿Cuanto cobra pa?")

#><

#Ingrso del pibe
Income = int(input())

#Condicionn de ingresos
if Income > 50000:
    print("""Los precios son los siguientes:
        1) 12000
        2) 15000
        3) 20000""")

#Monto a pagar todos los meses
    Res = int(input())

    #Tipo de pago de la opcion 1
    if Res == 1:
        print("Elijio el primer tipo de pago. Se les descontara todos los meses de su trajeta $12000")
        print("En total de todo el producto es: $60000 ")
        print("¿Desea pagar ahora o mas adelante? Ingrese si o no")

#Pasando todo a minuscula
        Res1 = input()
        Res1.upper

#Dijo que si
        if Res1 == "si":

        #Comienzo del bucle de pago
            while Counter < 5:
                print("Buenos dias, tardes o noche. Le vengo a cobrar los 12000 de este mes.")
                print("¿Desea pagar ahora o mas adelante? Ingre si o no")
                Res1 = input()
                Res1.upper
                Counter = Counter + 1

        #Fin del bucle
            print("Ya pago las 5 cuotas")
            print("Gracias por confiar en nosotros")

    #Dice que no 
        else: 
            print("Vayase a la mierda")

#Opcion 2
    if Res == 2:
        print("Elijio el primer tipo de pago. Se les descontara todos los meses de su trajeta $15000")
        print("En total de todo el producto es: $60000 ")
        print("¿Desea pagar ahora o mas adelante? Ingrese si o no")

#Pasando todo a minuscula
        Res1 = input()
        Res1.upper

#Dijo que si
        if Res1 == "si":

        #Comienzo del bucle de pago
            while Counter < 4:
                print("Buenos dias, tardes o noche. Le vengo a cobrar los 12000 de este mes.")
                print("¿Desea pagar ahora o mas adelante? Ingre si o no")
                Res1 = input()
                Res1.upper
                Counter = Counter + 1
    #Fin del bucle
            print("Ya pago las 4 cuotas")
            print("Gracias por confiar en nosotros")

#Dice que no 
        else: 
            print("Vayase a la mierda")

#Opcion 3
    if Res == 3:
        print("Elijio el primer tipo de pago. Se les descontara todos los meses de su trajeta $20000")
        print("En total de todo el producto es: $60000 ")
        print("¿Desea pagar ahora o mas adelante? Ingrese si o no")

#Pasando todo a minuscula
        Res1 = input()
        Res1.upper

#Dijo que si
        if Res1 == "si":

    #Comienzo del bucle de pago
            while Counter < 3:
                print("Buenos dias, tardes o noche. Le vengo a cobrar los 12000 de este mes.")
                print("¿Desea pagar ahora o mas adelante? Ingre si o no")
                Res1 = input()
                Res1.upper
                Counter = Counter + 1

    #Fin del bucle
            print("Ya pago las 3 cuotas")
            print("Gracias por confiar en nosotros")

#Dice que no 
        else: 
            print("Vayase a la mierda")



#Posee menos de 50000:
if Income < 50000:
    print("Debi a que tiene un poder aquicitivo menor de $50000, se le dara lo mismo pero con mas cuotas")
    print("""Los precios son los siguientes:
        1) 6000
        2) 10000
        3) 12000""")
    Res = int(input())

#Elijio la primera opcion
    if Res == 1:
        print("Perfecto elijio la opcion 1. son $6000 al mes por 10 meses")
        print("Desea pagar ahora. Si o No")
        Res1 = input()
        Res1.upper

#Dijo que si
        if Res1 == "si":

        #Comienzo del bucle de pago
            while Counter < 10:
                print("Buenos dias, tardes o noche. Le vengo a cobrar los 6000 de este mes.")
                print("¿Desea pagar ahora o mas adelante? Ingre si o no")
                Res1 = input()
                Res1.upper
                Counter = Counter + 1

        #Fin del bucle
            print("Ya pago las 10 cuotas")
            print("Gracias por confiar en nosotros")

#Elijio la segunda opcion
    if Res == 2:
        print("Perfecto elijio la opcion 1. son $10000 al mes por 6 meses")
        print("Desea pagar ahora. Si o No")
        Res1 = input()
        Res1.upper

#Dijo que si
        if Res1 == "si":

        #Comienzo del bucle de pago
            while Counter < 6:
                print("Buenos dias, tardes o noche. Le vengo a cobrar los 10000 de este mes.")
                print("¿Desea pagar ahora o mas adelante? Ingre si o no")
                Res1 = input()
                Res1.upper
                Counter = Counter + 1

        #Fin del bucle
            print("Ya pago las 6 cuotas")
            print("Gracias por confiar en nosotros")

#Elijio la opcion 
    if Res == 3:
        print("Perfecto elijio la opcion 1. son $12000 al mes por 5 meses")
        print("Desea pagar ahora. Si o No")
        Res1 = input()
        Res1.upper

#Dijo que si
        if Res1 == "si":

        #Comienzo del bucle de pago
            while Counter < 5:
                print("Buenos dias, tardes o noche. Le vengo a cobrar los 6000 de este mes.")
                print("¿Desea pagar ahora o mas adelante? Ingre si o no")
                Res1 = input()
                Res1.upper
                Counter = Counter + 1

        #Fin del bucle
            print("Ya pago las 5 cuotas")
            print("Gracias por confiar en nosotros")

    #Dice que no 
        else: 
            print("Vayase a la mierda")