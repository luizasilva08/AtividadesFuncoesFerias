jogadores = [ 
    {'nome': 'A', 'pontuacao': 50},
    {'nome': 'B', 'pontuacao': 120},
    {'nome': 'C', 'pontuacao': 80},
]

ordenados = sorted(jogadores, key=lambda jogador: 
                   jogador['pontuacao'], reverse=True)

print(ordenados)