## usan while crear un programa que me de una pregunta para responder y que solo tenga 3 opurtunidades para dar con la respuesta correcta

respuesta_correcta = "python"
intentos = 0

while intentos < 3:
    respuesta = input("¿Cuál es el lenguaje de programación que estamos usando? ")

    if respuesta.lower() == respuesta_correcta:
        print("Correcto")
        break
    else:
        intentos += 1
        print("Incorrecto.")

if intentos == 3:
    print("Se acabaron tus oportunidades. La respuesta era Python.")
