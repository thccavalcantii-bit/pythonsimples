""""

Iterável -> str, range, etc...
Iterador -> quem sabe entregar um valor por vez
next -> me entregue o próximo valor
iter -> me entregue seu iterador
"""
""""
texto = iter('thais') # Iterável 

iteratador = iter(texto) # Iterador

while True:
    try: 
        letra = next(iteratador)
        print(letra)
    except StopIteration:
        break
"""

# ou pode utilizar apenas o for 

texto = 'thais'
for letra in texto:
    print(letra)