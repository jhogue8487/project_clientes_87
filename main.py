from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

lista_clientes = []


# modelo de clientes
class Cliente(BaseModel):
    # validacion con pydantic
    id: int
    nombre: str
    descripcion: str | None = None


# Facturas (id, fecha, valor_total, cliente)
# Transacciones(id, vr_unitario, cantidad, factura_id)


class Facturas(BaseModel):
    id: int
    fecha: str
    valor_total: float
    cliente: Cliente


class Transacciones(BaseModel):
    id: int
    cantidad: int
    vr_unitario: float
    factura_id: int


@app.get("/clientes")
def listar_clientes():
    return {"Clientes": lista_clientes}


@app.get("/clientes/{id}")
async def listar_cliente(id: int):
    for i, obj_cliente in enumerate(lista_clientes):
        if obj_cliente.id == id:
            return obj_cliente
    raise HTTPException(
        status_code=400, detail=f"El cliente con id {id}, no se encuentra. "
    )


@app.post("/clientes", response_model=Cliente)
def crear_clientes(datos_cliente: Cliente):
    lista_clientes.append(datos_cliente)
    # return {"Mensaj": "Cliente creado", "Cliente": datos_cliente}
    return datos_cliente


@app.patch("/clientes/{id}")
async def editar_cliente(id: int, datos_cliente: Cliente):
    for i, obj_cliente in enumerate(lista_clientes):
        if obj_cliente.id == id:
            cliente_val = Cliente.model_validate(datos_cliente.model_dump())
            cliente_val.id = id
            lista_clientes[i] = cliente_val

    return {
        "mensaje": "Se actualizo el cliente satisfactoriamente.",
        "Cliente": cliente_val,
    }


# endpoint
@app.delete("/clientes/{id}")
def eliminar_clientes(cliente_id):
    lista_clientes.pop(cliente_id)
    return {"mensaje": "Cliente eliminado"}
