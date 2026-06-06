from pydantic import BaseModel


# modelo de clientes
class Cliente(BaseModel):
    # validacion con pydantic
    id: int
    nombre: str
    descripcion: str | None = None
