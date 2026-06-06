from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

lista_clientes = []


# modelo de clientes
class Cliente(BaseModel):
    # validacion con pydantic
    id: int
    nombre: str
    descripcion: str | None = None


@app.get("/clientes")
def listar_clientes():
    return {"Clientes": lista_clientes}


@app.post("/clientes", response_model=Cliente)
def crear_clientes(datos_cliente: Cliente):
    lista_clientes.append(datos_cliente)
    # return {"Mensaj": "Cliente creado", "Cliente": datos_cliente}
    return datos_cliente


"""
Crear otros dos modelos (Facturas y Transacciones), y crear los endpoint(get,post, put, delete)
Facturas (id, fecha, valor_total, cliente)
Transacciones(id, vr_unitario, cantidad, factura_id)
**instructor creo archivo . gitignore
"""
