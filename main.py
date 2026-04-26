import menus
from roleta import Roleta
from random import randint
def main():
    dificuldade = 'facil'
    while True:
        opcao = menus.menu_inicial()

        match opcao:
            case 1:
                tentativa = 3
                roleta = Roleta()
                if dificuldade == 'facil':
                    quantidade = 5
                elif dificuldade == 'intermediario':
                    quantidade = 10
                elif dificuldade == 'dificil':
                    quantidade = 20

                print("-"*40)
                print(f"INICIANDO NO NIVEL {dificuldade}.".upper())
                print()
                for i in range(quantidade):
                    roleta.inserir(input("Digite o valor do {}° elemento : ".format(i+1)).upper())
                print(roleta)
                girar = roleta.percusso(randint(1, 100))

                print("-"*40)
                while tentativa > 0:
                    print("Tentativas restantes: {}".format(tentativa))
                    print()
                    palpite = str(input("Digite seu palpite: "))

                    if palpite == girar:
                        print("Você acertou o palpite! VOCÊ GANHOU!")
                        print(f"O valor gerado pela roleta foi: {girar}")
                        print(f"O palpite do jogador foi: {palpite}")
                        break
                    else:
                        print("Você errou o palpite! VOCÊ PERDEU!")
                        if tentativa == 1:
                            print(f"O valor gerado pela roleta foi: {girar}")
                            print(f"O palpite do jogador foi: {palpite}")

                        tentativa -=1

            case 2:
                escolha = menus.menu_dificuldade()
                match escolha:
                    case 1:
                        dificuldade = 'facil'
                        print(f"Dificuldade alterada para {dificuldade}")
                    case 2:
                        dificuldade = 'intermediario'
                        print(f"Dificuldade alterada para {dificuldade}")
                    case 3:
                        dificuldade = 'dificil'
                        print(f"Dificuldade alterada para {dificuldade}")

            case 3:
                print("Obrigado por jogar. VOLTE SEMPRE!")
                print("Saindo do jogo...")
                break      

main()
