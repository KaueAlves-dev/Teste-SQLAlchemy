from models.models import engine, Base, Usuario, Filme
from sqlalchemy.orm import sessionmaker
from flask import Flask
from routes.index import bp

app = Flask(__name__)
app.register_blueprint(bp)

Session = sessionmaker(bind=engine)
session = Session()

# CREATE
def create_user(nome, idade):
  user = Usuario(nome=nome, idade=idade)
  session.add(user)
  session.commit()

def create_filme(titulo, genero, user_id):
  filme = Filme(titulo=titulo, genero=genero, dono_id=user_id)
  session.add(filme)
  session.commit()


# READ
def listar_users():
  users = session.query(Usuario).all()
  for user in users:
    print(f"\nid: {user.id}\nnome: {user.nome}\nidade: {user.idade}\n")

def listar_filmes():
  filmes = session.query(Filme).all()
  for filme in filmes:
    print(f'\nid: {filme.id}\ntitulo: {filme.titulo}\ngenero: {filme.genero}')    

# UPDATE
def update_user(id, new_nome=None, new_idade=None):
  user = session.query(Usuario).filter_by(id=id).first()
  if user:
    if new_nome:
      user.nome = new_nome

    if new_idade:
      user.idade = new_idade  

    session.commit()  
    print(f'usuario de id: {id}, atualizado com sucesso')

  else:
    print('usuario não encontrado')


def update_filme(id, new_titulo=None, new_genero=None):
  filme = session.query(Filme).filter_by(id=id).first()
  if filme:
    if new_titulo:
      filme.titulo = new_titulo

    if new_genero:
      filme.genero = new_genero

    session.commit()  
    print(f'Filme de id: {filme.id}, atualizado com sucesso')
  else:
    print('Filme não encontrado')    

# DELETE
def delete_user(nome):
  user = session.query(Usuario).filter_by(nome=nome).first()  

  if user:
    session.delete(user)
    session.commit()
    print('usuario deletado')    

  else:
    print('usuario não encontrado ')

def delete_filme(titulo):
  filme = session.query(Filme).filter_by(titulo=titulo).first()
  if filme:
    session.delete(filme)   
    session.commit() 
    print('filme deletado')    

  else:
    print('filme não encontrado ') 

def main():

  create_user('kaue', 20)
  listar_users()
  update_user(1, 'kaue alves')
  listar_users()
    

if __name__ == "__main__":
  Base.metadata.create_all(engine)
  app.run(debug=True)
  