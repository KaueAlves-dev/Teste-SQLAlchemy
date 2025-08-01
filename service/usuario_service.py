from dao.dao import UsuarioDao
from dto.dto import UsuarioDTO


class UsuarioService():

  def __init__(self):
    self.dao = UsuarioDao()

  def create_user(self, user_dto: UsuarioDTO):
    
    user_model, status_code = self.dao.create_user(user_dto)

    if status_code != 201:
      raise ValueError(
            {'message': 'erro ao criar usuário',
              'error': True,
               'status_code': status_code
               }) 
    
    return UsuarioDTO.from_model(user_model).to_dict()
  
  def listar_users(self):
    users_list, status_code = self.dao.listar_users()

    if status_code != 200:
      raise ValueError(
            {'message': 'erro ao listar usuários',
              'error': True,
               'status_code': status_code
               }) 
    
    result_list = []
    for user in users_list:
      user_dict = UsuarioDTO.from_model(user).to_dict()
      result_list.append(user_dict)

    return result_list
  

  def delete_user(self, user: UsuarioDTO):
    user_deleted, status_code = self.dao.delete_user(user)

    if status_code != 200:
      raise ValueError(
            {'message': 'erro ao deletar usuário',
              'error': True,
               'status_code': status_code
               }) 
    
    return UsuarioDTO.from_model(user_deleted).to_dict()
  

  def update_user(self, user: UsuarioDTO):
    user_updated, status_code = self.dao.update_user(user)

    if status_code != 200:
      raise ValueError(
            {'message': 'erro ao atualizar usuário',
              'error': True,
               'status_code': status_code
               }) 
    
    return UsuarioDTO.from_model(user_updated).to_dict()






