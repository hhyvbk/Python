#Nombre del paciente 
print ("Ingrese su nombre y apellido")
Paciente= input()

#Tipo de codigo
print ("¿Que tipo de codigo de identificacion de la enfermedad?")
CodigFa = input()
CodigF2 = (CodigFa[-2])
CodigF1 =int(CodigFa[-1])
CodigF = CodigFa[0]
CodigF.lower()

#Si los dos ultimos son mayores de "10"
if CodigF2 > "10":
    CodigF1 = int(CodigF2)

#Monto base por el tratamiento
print ("Monto basea a paga por el tratamiento:")
Monto_Base = int(input())

#Si el tratataiento se encuntra en el rango de a-l
if 'a' <= CodigF <= 'l':
    CodigF1= int(CodigFa[-1])/10
    Monto = Monto_Base + 25000
    Monto1= (Monto * CodigF1)
    Monto_Final = (Monto + Monto1)

#Empieza con j y tiene 2 digitos 
    if CodigF == "j":
#Si los digitos sacados son mayores que 10
        if CodigF1 > 10:
            Monto = Monto_Base * 0.15
            Monto_Final  = Monto_Base + Monto
            if Monto_Final > 25000:
                Monto_Final = 25000

#Si el ultimo digito es 0
    if Monto1 == 0:
        Monto_Final = Monto

#Tratamiento en el rango de m-z excluyendo a u
if 'm' <= CodigF <= 'z' and CodigF != 'u':
    CodigF1 = int(CodigFa[-1])/10
    Monto = Monto_Base + 40000
    Monto1 = int(Monto*CodigF1)
    Monto_Final = (Monto+Monto1)

    if CodigF == "p" and CodigF1 != 7 and 8:
        Monto = Monto_Base + 40000
        Monto1 = Monto * 0.18
        Monto_Final = (Monto+Monto1)

#Si la multiplicacio de cero
    if Monto_Final == 0:
        Monto_Final = Monto

#Tratamineto de u
if CodigF == 'u':
    CodigF1 = int(CodigFa[-1])/10
    Monto = Monto_Base + 100000
    Monto1 = int(Monto * CodigF1)
    Monto_Final = (Monto + Monto1)

#Si la multiplicacion da cero
    if Monto_Final == 0:
        Monto_Final = Monto


#Precio a pagar y cargo de plata por el paciente
print(f'Precio a pagar: {Monto_Final}')
print (f'Codigo de la enfermedad puesta: {CodigFa}')
print(f'Nombre del paciente: {Paciente}')
