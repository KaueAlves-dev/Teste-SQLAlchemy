from models.models import Usuario, Filme, LoginModel

class UsuarioDTO():

  def __init__(self, nome: str = None, idade: int = None, id: int = None):
    self.id = id
    self.nome = nome
    self.idade = idade

  @classmethod
  def from_model(cls, user: Usuario):
    return cls(user.nome, user.idade, user.id)
  
  @classmethod
  def from_dict(cls, data: dict):
    return cls(data.get('nome', None), data.get('idade', None), data.get('id', None))
  
  def to_dict(self):
    return {
            'id': self.id,
            'nome': self.nome,
            'idade': self.idade
    }
  
class LoginDTO():

  def __init__(self, nome: str = None, senha: int = None, id: int = None):
    self.id = id
    self.nome = nome
    self.senha = senha

  @classmethod
  def from_model(cls, user: LoginModel):
    return cls(user.nome, user.senha, user.id)
  
  @classmethod
  def from_dict(cls, data: dict):
    return cls(data.get('nome', None), data.get('senha', None), data.get('id', None))
  
  def to_dict(self):
    return {
            'id': self.id,
            'nome': self.nome,
            'senha': self.senha
    }  
  
class FilmeDTO():

  def __init__(self, id, titulo, genero, dono_id):
    self.id = id
    self.titulo = titulo
    self.genero = genero
    self.dono_id = dono_id


  @classmethod
  def from_model(cls, filme: Filme):
    return cls(filme.id, filme.titulo, filme.genero, filme.dono_id)
  
  @classmethod
  def from_dict(cls, filme: dict):
    return cls(filme['titulo'], filme['genero'], filme['dono_id'])
  
  def to_model(self, filme: dict):
    return Filme(self.filme)
  
  def to_dict(self):
    return {
            'id': self.id,
            'titulo': self.titulo,
            'genero': self.genero,
            'dono_id': self.dono_id
    }
  

