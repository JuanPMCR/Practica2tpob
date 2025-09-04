lista = []
print("ingresa una frase")
l = input(": ")

print("frase: " + l)

lista = l.split()
print(lista)

for sep in lista :
    print(sep.upper())
else : 
    print("Fin de la lista")
    
pal = input("cuenta una palabra de la frase: ")
print("palabra " + pal, "aparece:", lista.count(pal))

rem = input("remplaza una palabra: ")
por = input("palabra por remplazar: ")

print("frase vieja: ", lista, "frase nueva: ", l.replace(rem,por))