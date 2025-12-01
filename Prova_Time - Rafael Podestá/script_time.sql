create database campeonato;
use campeonato;

create table time(
	id int not null auto_increment,
    nome_time varchar(45),
    tecnico varchar(20),
    ano_fundacao int,
    pontuacao_campeonato float,
    primary key(id)
    );


