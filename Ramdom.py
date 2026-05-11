import random
import string
Lista = []
#Abcecedario en mayusculas
Abc = string.ascii_uppercase

#Abecedario en minusculas
abc = string.ascii_lowercase

#Abecedario en mayusculas y minusculas
Abc1 = string.ascii_letters

#Sacara abecedario en mayusculas y numeros del 0 al 9
NumAbc = string.ascii_uppercase + string.digits

#Saca abecedario en minusculas y numeros del 0 al 9
NumAbc1 = string.ascii_lowercase + string.digits

#Sacar abecedario en mayuscula, mimusculas y numeros del 0 al 9
NumAbc2 = string.ascii_letters + string.digits

#Ingreso de datos para la contraceña
print ("""¿Que tipo de contraseña quiere tener?
    1) Solo números
    2) Solo letras (mayusculas y/o minusculas)
    3)Combinación de ambas""")

#Seleccion de las distintas opciones
Res = int(input())

#Cantidad de caracteres
print("Cuantos caracteres desea tener")
Carac = int(input())

#Elijio 1
if Res == 1:
    print ("Desea hacer la contaseña en numeros. Usaremos números de 0 al 9.")

#Buscar numeros alotorias desde 0 a 9 
    for i in range (Carac):
        Passwort = random.randint(0,9)

#Almacenaminto de la contraceña
        Lista.append(Passwort)

#Elijio 2
if Res == 2:
    print("¿Desea poner algunas mayusculas en la contraseña? Ponga: si o no y si desea poner enre mayusculas y minusculas ponga: todo ")
    Res1 = input()
    Res1.lower

#Elijio si 
    if Res1 == "si":
        for i in range(Carac):
            Letra = random.choice(Abc)
            Lista.append(Letra)

#Elijio no
    if Res1 == "no":
        for i in range(Carac):
            Letra1 = random.choice(abc)
            Lista.append(Letra1)
#Elijio todo
    if Res1 == "todo":
        for i in range(Carac):
            Letra = random.choice(Abc1)
            Lista.append(Letra)

#Elijio 3
if Res == 3:
    print("""Desea hacer una contraseña con valores de números o abeceadario.
        1) Solo mayusculas
        2) Solo minusculas
        3) Mayusculas y minusculas""")
    Res1 = int(input())

#Elijio 1 
    if Res1 == 1:
        for i in range(Carac):
            Letra = random.choice(NumAbc)
            Lista.append(Letra)

#Elijio 2
    if Res1 == 2:
        for i in range(Carac):
            Letra = random.choice(NumAbc1)
            Lista.append(Letra)

#Elijio 3
    if Res1 == 3:
        for i in range(Carac):
            Letra = random.choice(NumAbc2)
            Lista.append(Letra)

#Contraceña hecha
print("Contraseña: ", *Lista, sep="")