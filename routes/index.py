from flask import Blueprint, request
from dto.dto import UsuarioDTO
from dao.dao import UsuarioDao
from service.usuario_service import UsuarioService
from utils.error import build_error_message
import json


bp = Blueprint("bp", __name__)

@bp.route('/create-user', methods=['POST'])
def create_user():
  try:
    user_entity = UsuarioDTO.from_dict(request.json)
    service_user = UsuarioService()
    user_dict = service_user.create_user(user_entity)

    return json.dumps(user_dict), 201
  
  except ValueError as e:
    return build_error_message(e)


@bp.route('/list-users', methods=['GET'])
def list_users():
  try:
    service_user = UsuarioService()
    users_list = service_user.listar_users()

    return json.dumps(users_list), 200
  
  except ValueError as e:
    return build_error_message(e)

@bp.route('/update-user', methods=['PUT'])
def update_user():
  try:
    user_entity = UsuarioDTO.from_dict(request.json)
    service_user = UsuarioService()
    user_updated = service_user.update_user(user_entity)
    
    return json.dumps(user_updated), 200
  
  except ValueError as e:
    return build_error_message(e)


@bp.route('/delete-user', methods=['DELETE'])
def delete_user():
  try:
    user_entity = UsuarioDTO.from_dict(request.json)
    service_user = UsuarioService()
    user_deleted = service_user.delete_user(user_entity)

    return json.dumps(user_deleted), 200

  except ValueError as e:
    return build_error_message(e)