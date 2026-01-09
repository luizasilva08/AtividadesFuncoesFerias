def potencia(b, e=2):
    return b ** e

# o e=2 serve para se caso o segundo parametro não for inserido, a função usa o 2
print(potencia(2))

b=int(input('Insira um número de base: '))
e=int(input('Insira um número como expoente: '))

print(potencia(b,e))