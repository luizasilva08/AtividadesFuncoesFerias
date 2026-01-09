def contar_vogais(palavra):
    vogais = 'aeiou'
    contador = 0

    for letra in palavra.lower():               # o .lower ignora a diferença entre maiúsculas e minúsculas
        if letra in vogais:
            contador = contador + 1

    return contador

p=input('Insira uma palavra: ')
print('Número de vogais: ', contar_vogais(p))

