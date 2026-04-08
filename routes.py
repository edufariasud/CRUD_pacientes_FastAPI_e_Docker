from fastapi import APIRouter
from bson import ObjectId
from database import pacientes_collection
from schemas import Paciente

router = APIRouter()

# GET - Listar todos os pacientes
@router.get("/pacientes")
def list_pacientes():
    pacientes = []

    for paciente in pacientes_collection.find():
        paciente["_id"] = str(paciente["_id"])
        pacientes.append(paciente)

    return pacientes

# POST - Criar paciente
@router.post("/pacientes")
def create_paciente(paciente: Paciente):
    paciente_dict = paciente.model_dump()
    result = pacientes_collection.insert_one(paciente_dict)

    return {
        "message": "Paciente criado com sucesso",
        "id": str(result.inserted_id)
    }

# GET - Buscar paciente por ID
@router.get("/pacientes/{paciente_id}")
def get_paciente(paciente_id: str):
    paciente = pacientes_collection.find_one({"_id": ObjectId(paciente_id)})

    if paciente:
        paciente["_id"] = str(paciente["_id"])
        return paciente
    return {"error": "Paciente não encontrado"}

# PUT - Atualizar paciente
@router.put("/pacientes/{paciente_id}")
def update_paciente(paciente_id: str, paciente: Paciente):
    paciente_dict = paciente.model_dump()
    result = pacientes_collection.update_one(
        {"_id": ObjectId(paciente_id)},
        {"$set": paciente_dict}
    )
    if result.matched_count == 0:
        return {"error": "Paciente não encontrado"}
    return {"message": "Paciente atualizado com sucesso"}

# DELETE - Deletar paciente
@router.delete("/pacientes/{paciente_id}")
def delete_paciente(paciente_id: str):
    result = pacientes_collection.delete_one(
        {"_id": ObjectId(paciente_id)}
    )
    if result.deleted_count == 0:
        return {"error": "Paciente não encontrado"}
    return {"message": "Paciente deletado com sucesso"}