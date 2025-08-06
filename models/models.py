from sqlalchemy import create_engine, Column, Integer, Boolean, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship


# Conexão com banco SQLite (arquivo local)
engine = create_engine("sqlite:///meu_banco.db")

Base = declarative_base() # serve de base para criação das classes


class Usuario(Base):

  __tablename__ = "usuarios"

  id = Column("id", Integer, primary_key=True, autoincrement=True) # vc pode dizer qual o nome da coluna ou nao
  nome = Column(String, nullable=False)
  idade = Column(Integer, nullable=False)
  ativo = Column(Boolean, default=True)

  filmes = relationship("Filme", back_populates="dono") # primeiro o nome da classe e nessa varivel, consigo acessar todos os filmes relacionados a esse usuario



class Filme(Base):
  __tablename__ = "filmes"

  id = Column(Integer, primary_key=True, autoincrement=True)
  titulo = Column(String, nullable=False)
  genero = Column(String, nullable=False)
  dono_id = Column(Integer, ForeignKey('usuarios.id')) # da tabela usuarios, o id

  dono = relationship("Usuario", back_populates="filmes")


class LoginModel(Base):
  __tablename__= 'login-users'

  id = Column(Integer, primary_key=True, autoincrement=True)
  nome = Column(String, nullable=False)
  senha = Column(String, nullable=False)


