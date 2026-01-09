def valida_senha(senha):
    if len(senha) >= 8:
        return True
    else:
        return False
    
senha=input('Crie uma senha: ')

print(valida_senha(senha))