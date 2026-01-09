pares=[]
lista = []
sit='s'

def filtrar_pares(numeros):
    for i in numeros:
        if (i%2==0):
            pares.append(i)
    return pares

while (sit=='s'):
    n = int(input('Insira um número na lista: '))
    lista.append(n)
    sit=input('Você quer continuar adicionando? (s/n): ')

print(lista)
print('Os numeros pares desta lista:', filtrar_pares(lista))