from model import Time

SQL_SELECT_CAMPEONATO = 'SELECT * FROM time'
SQL_SELECT_TIME_ID = 'SELECT * FROM time WHERE id=%s'

SQL_INSERT_TIME = ('INSERT INTO time '
'(nome_time, tecnico, ano_fundacao, pontuacao_campeonato) '
'VALUES (%s, %s, %s, %s)')

SQL_UPDATE_TIME = ('UPDATE time SET nome_time=%s, '
    'tecnico=%s, ano_fundacao=%s, pontuacao_campeonato=%s '
    'WHERE id=%s')

SQL_DELETE_TIME = 'DELETE FROM time WHERE id=%s'

class TimeDao:
    def __init__(self, conn):
        self.__conn = conn

    def salvar(self, time):
        cursor = self.__conn.cursor()
        # insert
        if time.id is None:
            cursor.execute(SQL_INSERT_TIME,
                (time.nome_time, time.tecnico,
                 time.ano_fundacao, time.pontuacao_campeonato))
            time.id = cursor.lastrowid
        else:# update
            cursor.execute(SQL_UPDATE_TIME,
                (time.nome_time, time.tecnico, time.ano_fundacao,
                 time.pontuacao_campeonato, time.id))

        self.__conn.commit()
        return time
    
    def listar(self):
        cursor = self.__conn.cursor()
        cursor.execute(SQL_SELECT_CAMPEONATO)
        lista_tuplas = cursor.fetchall()
        lista_time = self.__traduz_lista_times(lista_tuplas)
        return lista_time
    
    def listar_por_id(self, id):
        cursor = self.__conn.cursor()
        cursor.execute(SQL_SELECT_TIME_ID, (id,))
        tupla = cursor.fetchone()
        cont = self.__traduz_um_time(tupla)
        return cont
    
    def deletar(self, id):
        cursor = self.__conn.cursor()
        cursor.execute(SQL_DELETE_TIME, (id,))
        self.__conn.commit()
    
    def __traduz_um_time(self, tupla):
        cont = Time(tupla[1], tupla[2], tupla[3], tupla[4], tupla[0])
        return cont
    
    def __traduz_lista_times(self, lista):
        lista_times = []
        for tupla in lista:
            cont = self.__traduz_um_time(tupla)
            lista_times.append(cont)
        return lista_times