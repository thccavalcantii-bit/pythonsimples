#crie funções que duplicam, triplicar, e quadruplicar


def criar_multiplicador(multiplicador):
    def multiplicar(numero):
        return numero * multiplicador
    return multiplicar

duplicar = criar_multiplicador(2)
triplicar = criar_multiplicador(2)
quadruplicar = criar_multiplicador(2)

print(duplicar(2))
print(triplicar(3))
print(quadruplicar(4))



