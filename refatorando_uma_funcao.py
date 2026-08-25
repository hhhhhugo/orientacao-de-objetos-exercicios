class Musica:
    musicas_lista = []
    def __init__(self, nome='', artista='', duracao=0):
        self.nome = ''
        self.artista = ''
        self.duracao = int
        Musica.musicas_lista.append(self)
    def __str__(self):
        return f'{self.nome} | {self.artista} | {self.duracao}'
            
    def listar_musica():
        for musicas in Musica.musicas_lista:
             print (f'{musicas.nome} | {musicas.artista} | {musicas.duracao}')
musica1 =Musica()
musica1.nome = 'login screen'
musica1.artista= 'Jeff Chen'
musica1.duracao= 100 

print(vars(musica1))
    