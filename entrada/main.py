import os

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Servicio entrada")

PROCESADOR_URL = os.getenv("PROCESADOR_URL", "http://procesador:8001")


class DatosPedido(BaseModel):
    cantidad: int = Field(gt=0)
    precio_unitario: float = Field(gt=0)


@app.post("/subtotal")
async def obtener_subtotal(datos: DatosPedido):

    try:
        async with httpx.AsyncClient(timeout=10.0) as cliente:

            respuesta = await cliente.post(
                f"{PROCESADOR_URL}/calcular", json=datos.model_dump()
            )

            respuesta.raise_for_status()

            return respuesta.json()

    except httpx.HTTPError as error:
        raise HTTPException(status_code=502, detail=f"Error al comunicarse: {error}")


@app.get("/salud")
def salud():
    return {"servicio": "entrada", "estado": "activo"}
