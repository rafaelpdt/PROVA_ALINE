import mysql.connector
from dao.TimeDao import TimeDao
from model import Time

if __name__ == '__main__':

    try:
        mysql_conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='123456',
            database='campeonato'
        )

        dao = TimeDao(mysql_conn)

        time1 = Time('Cruzeiro', 'Leonardo Jardim', 1921, 68)
        time2 = Time('Flamengo', 'Filipe Luis', 1910, 75)
        

        #salvar registro
        '''dao.salvar(time2)'''
        
        
        #listar por id
        '''time = dao.listar_por_id(3)
        print(time)'''


        #listar todos os regitros
        '''lista_time = dao.listar()
        for time in lista_time:
            print(time.nome_time, time.tecnico, time.ano_fundacao, time.pontuacao_campeonato)'''


        #deletar
        '''dao.deletar(2)'''
            
        #teste de conexão
        '''print('Conectou')'''
    except Exception as e:
        print(e)