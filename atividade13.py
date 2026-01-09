def cria_email(nome, sobrenome):
    email = nome.lower() + '.' + sobrenome.lower() + '@empresa.com.br'
    return email

nome=input('Insira o seu nome: ')
sobrenome=input('Insira o seu sobrenome: ')

print('Este é seu email:', cria_email(nome,sobrenome))