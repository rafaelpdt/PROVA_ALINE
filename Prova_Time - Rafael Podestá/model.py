class Time:
        
    def __init__(self, nome_time, tecnico, ano_fundacao, pontuacao_campeonato, id=None):
        self.nome_time = nome_time
        self.tecnico = tecnico
        self.ano_fundacao = ano_fundacao
        self.pontuacao_campeonato = pontuacao_campeonato
        self.id = id
    
    def __str__(self):
        return f'{self.nome_time},{self.tecnico}'