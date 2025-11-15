class Classe:
    def __init__(self, nome, dado_vida, armas, habilidades):
        self.nome = nome
        self.dado_vida = dado_vida
        self.armas = armas
        self.habilidades = habilidades


class Guerreiro(Classe):
    def __init__(self):
        super().__init__(
            nome="Guerreiro",
            dado_vida="1d8",
            armas="Todas",
            habilidades=["Ataque Poderoso", "Uso de Armaduras Pesadas"]
        )


class Mago(Classe):
    def __init__(self):
        super().__init__(
            nome="Mago",
            dado_vida="1d4",
            armas="Armas simples",
            habilidades=["Magias", "Conhecimento Arcano"]
        )


class Ladino(Classe):
    def __init__(self):
        super().__init__(
            nome="Ladino",
            dado_vida="1d6",
            armas="Armas leves",
            habilidades=["Ataque Furtivo", "Furtividade"]
        )
