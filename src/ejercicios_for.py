## 1. crear una lista de ingredientes ["camote","papa","queso","huevo"] crear un programa que rrecora con for los elementos de la lista y 
# me retorne el valor y su indice del ingrediente "queso"

ingredientes:list[str] = ["camote", "papa", "queso", "huevo"]

for i in ingredientes:
    if i == "queso":
        print("el valor es:", i)
        print("el indice es:", {ingredientes.index(i)})


## 2. del siguiente texto "errar es umano dio el pato bajandose de la gallina" encontrar el error ortografico y corregir por el correcto

texto:str="errar es umano dijo el pato bajandose de la gallina"
lista_texto:list=texto.split(" ")
for i in lista_texto:
    if i=="umano":
        lista_texto[lista_texto.index("umano")]="humano"
print(" ".join(lista_texto))
## opcion2
texto_corregido:str=texto.replace("umano","humano")
print(texto_corregido)          