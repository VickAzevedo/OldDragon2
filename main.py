from atributos import GeradorAtributos
from personagem import Personagem
from racas import Humano, Elfo, Anao
from classes import Guerreiro, Mago, Ladino

def escolher_estilo():
    while True:
        print("\nEscolha o estilo de atributos:")
        print("1 - Clássico (3d6)")
        print("2 - Aventureiro (4d6, descarta o menor)")
        print("3 - Heróico (2d6 + 6)")
        escolha = input("> ")
        if escolha in ["1", "2", "3"]:
            return int(escolha)
        print("Opção inválida.")


def escolher_raca():
    while True:
        print("\nEscolha a raça:")
        print("1 - Humano")
        print("2 - Elfo")
        print("3 - Anão")

        r = input("> ")

        if r == "1":
            return Humano()
        elif r == "2":
            return Elfo()
        elif r == "3":
            return Anao()

        print("Opção inválida.")


def escolher_classe():
    while True:
        print("\nEscolha a classe:")
        print("1 - Guerreiro")
        print("2 - Mago")
        print("3 - Ladino")

        c = input("> ")

        if c == "1":
            return Guerreiro()
        elif c == "2":
            return Mago()
        elif c == "3":
            return Ladino()

        print("Opção inválida.")


def main():
    gerador = GeradorAtributos()

    print("\n=== CRIADOR DE PERSONAGEM OLD DRAGON ===")
    nome = input("Nome do personagem: ")

    estilo = escolher_estilo()

    if estilo == 1:
        atributos = gerador.gerar_classico()
        estilo_nome = "Clássico"
    elif estilo == 2:
        atributos = gerador.gerar_aventureiro()
        estilo_nome = "Aventureiro"
    else:
        atributos = gerador.gerar_heroico()
        estilo_nome = "Heróico"

    raca = escolher_raca()
    classe = escolher_classe()

    personagem = Personagem(nome, atributos, estilo_nome, raca, classe)

    personagem.exibir_ficha()

    salvar = input("\nDeseja salvar a ficha? (s/n): ").lower()
    if salvar == "s":
        personagem.salvar_em_arquivo()


if __name__ == "__main__":
    main()
