def converter_celsius(c):
    return (c * 9/5 + 32)

c=float(input('Insira o valor em Celsius: '))
print('Em Fahrenheit: ', converter_celsius(c))