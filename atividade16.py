def config_usuario(nome, **kwargs):
    print('Nome do usuário:', nome)
    print('\nConfiguracoes: ')

    for chave, valor in kwargs.items():              
        print(chave + ':', valor)

config_usuario(                               '''nome é um parametro posicional obrigatório'''
'Maria',                                      #Já o **kwargs recebe qualquer quantidade de argumentos nomeados
Cidade = 'SP',                                #Eles chegam como um dicionário
Idioma='Português',
Tema='Escuro'
    )