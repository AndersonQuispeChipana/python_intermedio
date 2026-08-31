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