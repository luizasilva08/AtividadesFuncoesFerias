lista = []
sit='s'

def media_lista(lista):
    return (sum(lista) / len(lista))

while (sit=='s'):
    n = int(input('Insira um número na lista: '))
    lista.append(n)                                            # o .append adiciona um número/string
    sit=input('Você quer continuar adicionando? (s/n): ')

print(lista)
print('Média Aritmética da lista: ', media_lista(lista))