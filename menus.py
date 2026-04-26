def menu_inicial():     #Menu inicial com opções: Jogar, Aumentar Dificuldade e Sair.
    print("-"*40)
    print("[1] Jogar")
    print("[2] Aumentar Dificuldade")
    print("[3] Sair")
    opcao = int(input("Escolha uma opção do jogo: "))
    return opcao

def menu_dificuldade():
    print("-"*40)
    print("[1]Fácil")
    print("[2]Intermediário")
    print("[3]Difícil")
    opcao = int(input("Escolha uma opcao de dificuldade: "))
    print("-"*40)
    return opcao
