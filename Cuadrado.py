import sys
#Ingreso de datos
print("Veremos si desea sacar el area de un trinagulo isoceles, escaleno y equilatero.")
print ("""Que tipo de triangulo desea sacar el area:
    1) Isoceles
    2) Equilatero
    3) Escaleno""")

#Primera respuesta
Res = int(input())

#Elijio opcion 1
if Res == 1:
    print("Elijio el triangulo isoceles.")
    print("El triangulo isoceles tiene. Dos lados iguales y uno desigual. Vamos a calcular el area del triangulo.")
    print ("Ingrese los dos daots necesarios.")
    Isoce_Lados = float(input())
    Isoce_Base = float(input())

#Respuesta si los lados son iguales
    if Isoce_Lados == Isoce_Base:
        print ("¿Usted se cayo de chiquito? porque por la respuesta parece que si.")
        print (f'El unico trinagulo que tiene las 3 partes iguales es Equilatero. Tiene estos valores: {Isoce_Lados}, {Isoce_Lados} y {Isoce_Base} ')

#Forzamos la detencion del codigo en esta parte
        sys.exit()

#Calcular la altura del triangulo
    Isoce_Altura = ((Isoce_Lados)**2 + (Isoce_Base)**2)
    Isoce_Altura = Isoce_Altura** 0.5
    Isoce_Altura = round(Isoce_Altura, 2)

#Calcular Area del trinagulo 
    Area = (Isoce_Base*Isoce_Altura) / 2
    print (f'El area del triangulo isoceles es: {Area}')
#Fin de la opcion 1

#Elijio la opcion 2
if Res == 2:
    print("Elijio el triangulo equilatero.")
    print("El triangulo equilatero tiene todos sus lados iguales. Vamos a calcular el area.")
    print ("Ingrese los dos daots necesarios.")
    Equila = float(input())

#Calcular Area del trinagulo 
    Area = (Equila * Equila) / 2
    print (f'El area del triangulo equilatero es: {Area}')
#Fin de la opcion 2

#Elijio la opcion 3
if Res == 3:
    print("Elijio el triangulo escaleno.")
    print("El triangulo escaleno tiene todos sus lados diferentes. Vamos a cualcular el area.")
    print ("Ingrese los dos datos necesarios.")
    Escale_Altura = float(input())
    Escale_Altura1 = float(input())
    Escale_Base = float(input())

#Respuesta si los lados son iguales
    if Escale_Altura == Escale_Altura1 == Escale_Base:
        print ("¿Usted se cayo de chiquito? por la respuesta parece que si.")
        print (f'El unico trinagulo que tiene las 3 partes iguales es equilatero. Tiene estos valores: {Escale_Altura}, {Escale_Altura} y {Escale_Base}')
    if Escale_Altura == Escale_Altura1:
        print ("¿Usted se cayo de chiquito? por por la respuesta parece que si.")
        print (f'El unico trinagulo que tiene las 2 partes iguales es isoceles. Tiene estos valores: {Escale_Altura}, {Escale_Altura} y {Escale_Base}')

#Forzamos la detencion del codigo en esta parte
        sys.exit()

#Calcular Area del trinagulo 
    Area = (Escale_Base * Escale_Altura) / 2
    print (f'El area del triangulo isoceles es: {Area}')