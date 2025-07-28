from models.models import Usuario, Filme

class UsuarioDTO():

  def __init__(self,id, nome, idade):
    self.id = id
    self.nome = nome
    self.idade = idade

  @classmethod
  def from_model(cls, user: Usuario):
    return cls(user.id, user.nome, user.idade)
  
  def to_dict(self):
    return {
            'id': self.id,
            'nome': self.nome,
            'idade': self.idade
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
  
  def to_dict(self):
    return {
            'id': self.id,
            'titulo': self.titulo,
            'genero': self.genero,
            'dono_id': self.dono_id
    }   
