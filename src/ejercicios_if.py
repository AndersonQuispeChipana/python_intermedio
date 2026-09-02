"""1. escriba un programa que acepte la opcion de dos jugadores en piedra-papel
-entrada: persona1=piedra,persona2=papel
-salida: gana persona2, papel envuelve piedra

2. escribe un programa que acepte 3 numers y calcule el minimo
- entrda: 7,4.8
- salida: 4

"""
persona1 = input("Persona 1, elige piedra, papel o tijera: ")
persona2 = input("Persona 2, elige piedra, papel o tijera: ")

if persona1 == persona2:
    print("Empate")
elif persona1 == "piedra" and persona2 == "papel":
    print("Gana persona2, papel envuelve piedra")
elif persona1 == "papel" and persona2 == "tijera":
    print("Gana persona2, tijera corta papel")
elif persona1 == "tijera" and persona2 == "piedra":
    print("Gana persona2, piedra aplasta tijera")
else:
    print("Gana persona1")




num1 = int(input("Ingrese el primer número: "))
num2 = int(input("Ingrese el segundo número: "))
num3 = int(input("Ingrese el tercer número: "))

minimo = num1

if num2 < minimo:
    minimo = num2

if num3 < minimo:
    minimo = num3

print("El mínimo es:", minimo)