class Personagem:

    def __init__(self, nome, atributos, estilo, raca, classe):
        self.nome = nome
        self.atributos = atributos
        self.estilo = estilo
        self.raca = raca
        self.classe = classe

    def exibir_ficha(self):
        print("\n" + "="*40)
        print(f" FICHA DO PERSONAGEM: {self.nome.upper()}")
        print("="*40)

        print(f"\nEstilo de geração: {self.estilo}")
        print(f"Raça: {self.raca.nome}")
        print(f"Classe: {self.classe.nome}")

        print("\n--- ATRIBUTOS ---")
        total = 0
        for atributo, valor in self.atributos.items():
            print(f"{atributo:<15}: {valor}")
            total += valor

        print(f"\nTotal de pontos: {total}")

        print("\n--- RAÇA ---")
        print(f"Movimento: {self.raca.movimento}")
        print(f"Infravisão: {self.raca.infravisao}")
        print(f"Alinhamento: {self.raca.alinhamento}")
        print("Habilidades Raciais:")
        for hab in self.raca.habilidades:
            print(f" - {hab}")

        print("\n--- CLASSE ---")
        print(f"Dado de Vida: {self.classe.dado_vida}")
        print(f"Armas permitidas: {self.classe.armas}")
        print("Habilidades da Classe:")
        for hab in self.classe.habilidades:
            print(f" - {hab}")

        print("="*40)

    def salvar_em_arquivo(self):
        nome_arquivo = f"ficha_{self.nome.lower()}.txt"
        with open(nome_arquivo, "w", encoding="utf-8") as f:
            f.write(f"FICHA DE PERSONAGEM: {self.nome}\n")
            f.write(f"Estilo: {self.estilo}\n")
            f.write(f"Raça: {self.raca.nome}\n")
            f.write(f"Classe: {self.classe.nome}\n\n")

            f.write("=== ATRIBUTOS ===\n")
            for atributo, valor in self.atributos.items():
                f.write(f"{atributo}: {valor}\n")

            f.write("\n=== RAÇA ===\n")
            f.write(f"Movimento: {self.raca.movimento}\n")
            f.write(f"Infravisão: {self.raca.infravisao}\n")
            f.write(f"Alinhamento: {self.raca.alinhamento}\n")
            f.write("Habilidades Raciais:\n")
            for hab in self.raca.habilidades:
                f.write(f"- {hab}\n")

            f.write("\n=== CLASSE ===\n")
            f.write(f"Dado de Vida: {self.classe.dado_vida}\n")
            f.write(f"Armas permitidas: {self.classe.armas}\n")
            f.write("Habilidades da Classe:\n")
            for hab in self.classe.habilidades:
                f.write(f"- {hab}\n")

        print(f"\nFicha salva como '{nome_arquivo}'!")
