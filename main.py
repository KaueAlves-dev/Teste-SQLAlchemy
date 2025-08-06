from models.models import engine, Base, Usuario, Filme
from sqlalchemy.orm import sessionmaker
from flask import Flask
from routes.index import bp
from flask_jwt_extended import JWTManager

jwt = JWTManager()
app = Flask(__name__)

app.config["JWT_SECRET_KEY"] = "minha-chave-secreta"

jwt.init_app(app)

app.register_blueprint(bp)

Session = sessionmaker(bind=engine)
session = Session()


# CREATE


def create_filme(titulo, genero, user_id):
  filme = Filme(titulo=titulo, genero=genero, dono_id=user_id)
  session.add(filme)
  session.commit()


# READ


def listar_filmes():
  filmes = session.query(Filme).all()
  for filme in filmes:
    print(f'\nid: {filme.id}\ntitulo: {filme.titulo}\ngenero: {filme.genero}')    

# UPDATE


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
def delete_filme(titulo):
  filme = session.query(Filme).filter_by(titulo=titulo).first()
  if filme:
    session.delete(filme)   
    session.commit() 
    print('filme deletado')    

  else:
    print('filme não encontrado ') 

def main():
  pass
    

if __name__ == "__main__":
  Base.metadata.create_all(engine)
  app.run(debug=True)
  