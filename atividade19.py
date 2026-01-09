def aplicar_funcao(lista, funcao):
    nova_lista = []

    for elemento in lista:
        nova_lista.append(funcao(elemento))
    return nova_lista

#Exemplo:

def dobro(x):
    return x * 2

numeros = [1, 2, 3, 4]

resultado = aplicar_funcao(numeros, dobro)
print(resultado)

# a função recebe uma nova lista e função, e para cada elemento da lista aplica a função e guarda o resultado em uma nova lista
#retorna a nova lista, sem alterar a original