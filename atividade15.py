sit='s'
lista = []

def somar_valores(*args):
    soma = 0
    for valor in args:
        soma = soma + valor
    return soma

while (sit=='s'):
    n = int(input('Insira um número na lista: '))
    lista.append(n)
    sit=input('Você quer continuar adicionando? (s/n): ')

print("A soma é:", somar_valores(*lista))

