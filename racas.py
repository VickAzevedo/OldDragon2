class Raca:
    def __init__(self, nome, movimento, infravisao, alinhamento, habilidades):
        self.nome = nome
        self.movimento = movimento
        self.infravisao = infravisao
        self.alinhamento = alinhamento
        self.habilidades = habilidades


class Humano(Raca):
    def __init__(self):
        super().__init__(
            nome="Humano",
            movimento=9,
            infravisao=0,
            alinhamento="Qualquer",
            habilidades=["Versatilidade (+1 atributo à escolha)"]
        )


class Elfo(Raca):
    def __init__(self):
        super().__init__(
            nome="Elfo",
            movimento=12,
            infravisao=18,
            alinhamento="Neutro",
            habilidades=["Percepção Aguçada", "Imunidade a Sono Mágico"]
        )


class Anao(Raca):
    def __init__(self):
        super().__init__(
            nome="Anão",
            movimento=6,
            infravisao=27,
            alinhamento="Leal",
            habilidades=["Resistência à Magia", "Visão Subterrânea"]
        )
