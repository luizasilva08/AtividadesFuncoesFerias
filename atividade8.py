lista = []
sit = 's'

def maior_numero(lista):
    maior = lista[0]
    for i in lista:
        if i>maior:
            maior = i
    return maior

while (sit=='s'):
    n = int(input('Insira um número na lista: '))
    lista.append(n)
    sit=input('Você quer continuar adicionando? (s/n): ')

print(lista)
print('O maior numero da lista é:', maior_numero(lista))