# control de flujo
## condicionales
### la sentencia if
esta sentencia al igual que en otros lenguajes de programacionen su escritura debemos añadir una `exprecion de comparacion`, terminando en dos puntos `:`
```python
temperatura float=40.0
if temperatura > 20:
    print("alta temperatura")
```
en este caso solo se ejecuta el bloque `if` si la condicion es falsa debemos usar la sentencia `else`.
```python
temp:int=40
if temp>35:
    print("temperatura alta")
else:
    print("temperatura normal")
```
podriamos tener muchas condicionales, lo que se llamaria tecnicamente **condiciones anidadas**
```python
temp:int=20
if temp <30:
    if temp <10:
        print("nivel azul mucho frio")
    else:
        print("nivel verde normal")
    else:
    if temp<30:
        print("nivel naranja")
    else:
        print("nivel rojo")
```
python ofrece una mejora en la escritura de condiciones anidadas, para ello podemos usar la sentencia `elif`.
```python
temp:int=20
if temp <30:
    if temp <10:
        print("nivel azul mucho frio")
    else:
        print("nivel verde normal")
    elif:temp<30:
        print("nivel naranja")
    else:
        print("nivel rojo")
```
### sentencia match-case
esta es una nueva sentencia condicional, similar a los if aninados:
```python
vocal:str="a"
match vocal:
    case "a":
        print("es una vocal")
    case "e":
        print("es una vocal")
    case "i":
        print("es una vocal")
    case "o":
        print("es una vocal")
    case "u":
        print("es una vocal")
    case _:
        print("es una consonante")
```
una manera de hacer el codigo mas corto es:
```python
vocal:str=input("ingrese una letra: ")
match vocal:
    case "a" |"e"|"i"|"o"|"u":
        print("es una vocal")
    case _:
        print("es una consonante")
```
## bucles
### la sentencia while
es el primer mecanismo que existe en python para repitir instrucciones.
la semantica tras esta sentencia es :`mientras se cumpla la condicion has algo`.
```python
salir:str="N"
while salir=="N":
    print("hola que tal")
    salir=input("deseas salir (S/N): ")
print("adios")
```
se puede cortar la ejecucion de un `while` haciendo el uso de `break`:
```python
respuesta_correcta = "python"
intentos = 0

while intentos < 3:
    respuesta = input("¿Cuál es el lenguaje de programación que estamos usando? ")

    if respuesta == respuesta_correcta:
        print("Correcto")
        break
    else:
        intentos += 1
        print("Incorrecto.")

if intentos == 3:
    print("Se acabaron tus oportunidades. La respuesta era Python.")
```
### la sentencia for
python permite recorrer aquellos tipos de datos que sean **iterables**,algunos ejemplos de tipo de datos que permiten ser iterados son: cadenas de texto, listas, diccionarios, ficheros.
```python
nombre:str="gargamel" # string, texto , cadena de texto
amigos:list[str]=['pepe','lucho','juan'] # lista de texto
alumno:dict[str:int|str]={
    "dni":32457643
    "nombre":"juancito"
}   # diccionario
```
A continuacion planteamos un ejemplo en el que vamos a recorrer una cadena de texto
```python
texto:str="hola mundo"
for letra in texto:
    print(letra)
```
la clave para entender el ejecicio es darse cuenta que el bucle va tomando en cada iterracion, cada uno de los elementos de la variable, en el ejemplo `letra` va tomando cada una de las letras que tiene`texto`.
la varable `letra` puede tomar cualquier nombre.
**romper un bucle for**
al igual que while para romper o terminar un bucle `for` debemos usar `break`.
*ojo* - para realizar la rotura se debe previamenete cumplir una condicional.
```python
texto:str="holis de donde eres y a donde vas"
for l in texto:
    print(l)
    if l == "a":
     break
else:
   print(l)
```
**secuencia de numeros**
es muy habitual hacer uso de secuencias en bucles, python aporta una funcion para realizar la secuencia de numeros `range()`, esta funcion devuelve o returnan flujo de numeros en el rango especificado.
su estructura es la siguiente:
la funcio funcion `ranne()`,puede recibir hasta tres parametros posicionales
-`star` - es *opcional* y tine valor por defecto `0`
-`stop` - es *obligatorio* (este valor siempre llega a 1 menos que el valor asignado)
-`step` - es *opcional* y tine valor por defecto `1` es el valor que ira incrementando.
```python
##1. deseamos mostrar los numeros del 0 al 5 con la funcion range
for numero in range(6):
    print(numero)
print("--------------------------")
##2. deseamos mostrar los numeros del 2 l 6
for numero in range(2,7):
    print(numero)
print("--------------------------")
##3. mostrar los pares que existen entre 1 y 10
for pares in range(2,11,2):
    print(pares)
```
> [!TIP] se suele utilizar nombres de variables `i,j,k` para lo que se denomina `contadores`. o la variable que va despues del `for`.