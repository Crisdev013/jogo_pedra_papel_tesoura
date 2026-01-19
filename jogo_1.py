"""
    Projeto: Jogo Pedra, Papel e Tesoura
    Autor: Cristiano Alves 
    Descrição: 
        Um simples jogo, aonde o usuario vai escolher uma opção entre pedra, papel ou tesoura, e 
        computador irá escolher. O programa irá mostrar o resultado. Logo após irá peguntar se 
        gostaria de jogar novamente, caso não queira, o programa irá finalizar.
"""

import random
      
opcoes = ['papel','pedra','tesoura']

while True:

    print('========== JOGO PEDRA PAPEL E TESOURA =========\n')

    usuario = input('Escolha uma opção: Pedra, papel ou Tesoura: ').lower()

    if usuario not in opcoes:
        print('\nOpção inválida! Escolha entre, Pedra, Papel ou Tesoura')
        continue

    computador = random.choice(opcoes)

    print(f'Você escolheu {usuario}')
    print(f'O Computador escolheu {computador}')

    if usuario == computador:
         print('Empate!')

    elif (usuario == 'pedra' and computador == 'tesoura') or \
         (usuario == 'tesoura' and computador == 'papel') or \
         (usuario == 'papel' and computador == 'pedra'):
            print('Você venceu! ')

    elif usuario in opcoes:
      print('Você Perdeu! ')


    #aqui o programa irá perguntar se o usuario vai jogar novamente.

    continuar = input('\nDeseja jogar mais uma vez? S/N: ').lower()
    
    if continuar != 's':
        print('Obrigado por jogar! ')
        break
    