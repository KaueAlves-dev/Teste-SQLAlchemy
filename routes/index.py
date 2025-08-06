from flask import Blueprint, request
from dto.dto import UsuarioDTO, LoginDTO
from dao.dao import UsuarioDao
from service.usuario_service import UsuarioService
from service.login_service import LoginService
from utils.error import build_error_message
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
import json

from models.models import LoginModel


bp = Blueprint("bp", __name__)

@bp.route('/register', methods=['POST'])
def register():
  try:
    user_dto = LoginDTO().from_dict(request.json)
    service_login = LoginService()
    result = service_login.register_user(user_dto)

    return json.dumps(result), 201

  except ValueError as e:
    return build_error_message(e)

@bp.route('/login', methods=['POST'])
def login():
  try:
    user_dto = LoginDTO().from_dict(request.json)
    service_login = LoginService()
    tokens = service_login.login(user_dto)

    return json.dumps(tokens), 200
  
  except ValueError as e:
    return build_error_message(e)


@bp.route('/refresh', methods=['GET'])
@jwt_required(refresh=True)
def refresh():
  try:
    id = get_jwt_identity()
    token = LoginService().refresh(id)

    return json.dumps(token), 200

  except ValueError as e:
    return build_error_message(e)


@bp.route('/create-user', methods=['POST'])
@jwt_required()
def create_user():
  try:
    user_entity = UsuarioDTO.from_dict(request.json)
    service_user = UsuarioService()
    user_dict = service_user.create_user(user_entity)

    return json.dumps(user_dict), 201
  
  except ValueError as e:
    return build_error_message(e)


@bp.route('/list-users', methods=['GET'])
@jwt_required()
def list_users():
  try:
    service_user = UsuarioService()
    users_list = service_user.listar_users()

    return json.dumps(users_list), 200
  
  except ValueError as e:
    return build_error_message(e)

@bp.route('/update-user', methods=['PUT'])
@jwt_required()
def update_user():
  try:
    user_entity = UsuarioDTO.from_dict(request.json)
    service_user = UsuarioService()
    user_updated = service_user.update_user(user_entity)
    
    return json.dumps(user_updated), 200
  
  except ValueError as e:
    return build_error_message(e)


@bp.route('/delete-user', methods=['DELETE'])
@jwt_required()
def delete_user():
  try:
    user_entity = UsuarioDTO.from_dict(request.json)
    service_user = UsuarioService()
    user_deleted = service_user.delete_user(user_entity)

    return json.dumps(user_deleted), 200

  except ValueError as e:
    return build_error_message(e)