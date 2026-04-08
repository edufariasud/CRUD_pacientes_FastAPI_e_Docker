from pydantic import BaseModel

class Paciente(BaseModel):
    nome: str
    idade: int
    cpf: str
    tipo_sanguineo: str