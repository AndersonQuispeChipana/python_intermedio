#*Ejercicio CONTROL_ACCESO:* Control de Acceso con Intentos (Bucle while y break)
#Escribe un programa que simule el acceso a una cuenta personal mediante una contraseña previamente definida (por ejemplo, "python123").
#- El usuario tiene un máximo de 3 intentos para ingresar la clave correcta.
#- Si ingresa la contraseña correcta, el programa debe mostrar "Acceso concedido" y terminar inmediatamente con break.
#- Si se equivoca, debe mostrar cuántos intentos le quedan.
#- Si agota los 3 intentos sin éxito, debe imprimir "Cuenta bloqueada por seguridad".

contraseña_correcta = "jajaja123"
intentos = 0

while intentos < 3:
    contraseña = input("Ingresa tu contraseña: ")

    if contraseña == contraseña_correcta:
        print("Acceso concedido")
        break
    else:
        intentos += 1
        intentos_restantes = 3 - intentos
        print("Contraseña incorrecta. Te quedan", intentos_restantes, "intentos.")

if intentos == 3:
    print("Cuenta bloqueada por seguridad")
