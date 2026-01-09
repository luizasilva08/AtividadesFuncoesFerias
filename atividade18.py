def calcular_fatorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return (n * calcular_fatorial(n-1))
    
n = int(input('Insira um número para calcular fatorial: '))
print(calcular_fatorial(n))