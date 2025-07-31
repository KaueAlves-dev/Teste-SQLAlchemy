from flask import Blueprint, request
from dto.dto import UsuarioDTO
from dao.dao import UsuarioDao
import json


bp = Blueprint("bp", __name__)

@bp.route('/create-user', methods=['POST'])
def create_user():
  user_entity = UsuarioDTO.from_dict(request.json)
  dao = UsuarioDao()
  user_model, status_code = dao.create_user(user_entity)

  return json.dumps(UsuarioDTO.from_model(user_model).to_dict()), status_code


@bp.route('/list-users', methods=['GET'])
def list_users():
  dao = UsuarioDao()
  lista = dao.listar_users()
  lista_users = []
  for user in lista:
    user_dict = UsuarioDTO.from_model(user).to_dict()
    lista_users.append(user_dict)

  return json.dumps(lista_users), 200



@bp.route('/delete-user', methods=['DELETE'])
def delete_user():
  user_entity = UsuarioDTO.from_dict(request.json)
  dao = UsuarioDao()
  user_model, status_code = dao.delete_user(user_entity)

  if status_code != 200:
    return json.dumps(user_model), status_code

  return json.dumps(UsuarioDTO.from_model(user_model).to_dict()), status_code