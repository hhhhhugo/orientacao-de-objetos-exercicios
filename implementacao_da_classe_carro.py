class Carro:
    def __init__(self, modelo, cor, ano):
        self.modelo = modelo
        self.cor = cor
        self.ano = ano

meu_carro =  Carro(modelo='Honda',cor='vermelho',ano=2010)
print(vars(meu_carro))       