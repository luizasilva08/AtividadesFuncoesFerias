def calculadora_simples(n1, n2, operador):
    if operador == '+':
        return n1 + n2
    elif operador == '-':
        return n1 - n2
    elif operador == '*':
        return n1 * n2
    elif operador == '/':
        if n2 == 0:
            return 'ERRO: divisão por zero'
        return n1 / n2
    else:
        return 'Operador invalido'
    
n1 = int(input('Insira o primeiro número: '))
n2 = int(input('Insira o segundo número: '))
operador =input('Escolha o operador (+, -, *, /): ')
print('RESULTADO:', calculadora_simples(n1, n2, operador))