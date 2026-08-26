class Restaurante:
    def __init__(self,nome='?',categoria='?',capacidade='?',nota_avaliacao='?',ativo=False):
        self.nome = nome
        self.categoria = categoria
        self.capacidade = capacidade
        self.nota_avaliacao = nota_avaliacao
        self.ativo = ativo

    def __str__(self):
        return f'{self.nome} | {self.categoria}'    

restaurante_1 = Restaurante(
    nome='pizza hut',
    categoria='Fast Food',
    capacidade= 30,
    nota_avaliacao= 3.2,
    ativo= True
)
restaurante_2 = Restaurante(nome='Bjorno',categoria='Italiana')
print(restaurante_1)