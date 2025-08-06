from models.models import Usuario, LoginModel
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from dto.dto import UsuarioDTO


class Session():
  def __init__(self):
    self.engine = create_engine("sqlite:///meu_banco.db")
    self.session = sessionmaker(bind=self.engine)()


class UsuarioDao(Session):

  def __init__(self):
    super().__init__()

  def create_user(self, user: UsuarioDTO):
    user_model = Usuario(nome=user.nome, idade=user.idade)
    self.session.add(user_model)
    self.session.commit()

    return user_model, 201 

  def listar_users(self):
    users_list = self.session.query(Usuario).all()
    if users_list:
      return users_list, 200

    return [], 200  


  def delete_user(self, user: UsuarioDTO):
    user_model = self.session.query(Usuario).filter_by(id=user.id, nome=user.nome).first()
    if user_model:
      self.session.delete(user_model)
      self.session.commit()
      return user_model, 200
    
    return {'msg': 'usuario nao encontrado'}, 404

  def update_user(self, user: UsuarioDTO):
    user_model = self.session.query(Usuario).filter_by(id=user.id).first()

    if user_model:
      if user.nome:
        user_model.nome = user.nome

      if user.idade:
        user_model.idade = user.idade

      self.session.commit()  
      return user_model, 200
    
    return {'msg': 'usuario nao encontrado'}, 404


class LoginDao(Session):

  def __init__(self):
    super().__init__()

  def register_user(self, user: LoginModel):
    self.session.add(user)
    self.session.commit()

    return True


  def find_user_by_name(self, user_nome: str):
    user_model = self.session.query(LoginModel).filter_by(nome=user_nome).first()

    if user_model:
      return user_model
    
    return False