## crear un programa de login que mientras que la persona no pona el usuario y contraseña correcto le siga pidiendo esa informacion si el
#  usuario/contraseña son correctos entonces darle un mensaje de bienbenida y salir del programa
usuario_correcto = "admin"
contraseña_correcta = "1234"

usuario = ""
contraseña = ""

while usuario := usuario_correcto or contraseña != contraseña_correcta:
    usuario = input("Ingrese su usuario: ")
    contraseña = input("Ingrese su contraseña: ")

    if usuario != usuario_correcto or contraseña != contraseña_correcta:
        print("Usuario o contraseña incorrectos. Intente nuevamente.")

print("Bienvenido al sistema")
