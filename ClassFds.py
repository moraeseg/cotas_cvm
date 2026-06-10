class Fundo_Cota:
    def __init__(self, cnpj, nome, anomes, dfCotaMes):
        self.cnpj = cnpj
        self.nome = nome
        self.anomes = anomes
        self.dfCotaMes = dfCotaMes

    def exibir_informacoes(self):
        print(f"cnpj: {self.cnpj}, Nome: {self.nome}")