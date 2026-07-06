## funções 
## def um bloco de código que executa uma tarefa.

#def saudacao():
   # print("olá !")
## Argumentos posicionais ordem correta
"""
def apresentar(nome, idade):
    print(f"meu nome é {nome} e minha idade é {idade}")

# A linha abaixo é OBRIGATÓRIA para o resultado aparecer:
apresentar("Thais", 31)
"""

# Argumentos nomeados informa qual valor pertence parâmetos
"""
def apresentar(nome, idade):
    print(f"Meu nome é {nome} e tenho {idade} anos")
apresentar(idade=31, nome="Thais")
"""
"""
cidade = "Olinda"

def teste():
    print(cidade)

teste()
"""

"""
Faça uma função que receba vários números usando *args e retorne:

a soma
o maior número
o menor número
"""
"""

def analise_numeros(*args):
    # calcular os três resultados solicitados 
    soma_total = sum(args)
    maior_numero = max(args)
    menor_numero = min(args)

# retorna os três valores de uma vez só 
    return soma_total, maior_numero, menor_numero
# testando a função e salvando os resultados em variáveis
resultado_soma, resultado_maior, resultado_menor = analise_numeros(10, 20, 30, 5)# Exibindo os resultados no terminal
print(f"A soma é: {resultado_soma}")
print(f"O maior número é: {resultado_maior}")
print(f"O menor número é: {resultado_menor}")
"""
"""
def filtrar_pares(*args):
    lista_pares = []
    for numero in args:
        if numero % 2 == 0:
         lista_pares.append(numero)
    return lista_pares
print(filtrar_pares(1, 2, 3, 4, 5, 6, 7, 8, 9))
"""
"""
def multiplicar_todos(*args):
    total = 1
    for numero in args:
        total = total * numero
        
    return total
print(multiplicar_todos(2, 3, 4))
        """
def criar_lista_presenca(*args):
    nomes_maiusculos = []
    for nome in args:
        nomes_maiusculos.append(nome.upper())
    return "\n".join(nomes_maiusculos)


print(criar_lista_presenca("ana", "pedro", "thais"))
