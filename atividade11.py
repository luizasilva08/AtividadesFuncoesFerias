def inverter_string(palavra):
    inverter = ''
    for letra in palavra:
        inverter = letra + inverter
    return inverter

p=input('Insira uma palavra: ')
print('A palavra invertida fica:',inverter_string(p))