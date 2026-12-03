from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Servicio procesador")


class DatosPedido(BaseModel):
    cantidad: int = Field(gt=0)
    precio_unitario: float = Field(gt=0)


@app.post("/calcular")
def calcular_subtotal(datos: DatosPedido):
    subtotal = datos.cantidad * datos.precio_unitario

    return {
        "cantidad": datos.cantidad,
        "precio_unitario": datos.precio_unitario,
        "subtotal": subtotal
    }


@app.get("/salud")
def salud():
    return {"servicio": "procesador", "estado": "activo"}