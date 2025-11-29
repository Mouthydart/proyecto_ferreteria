from pydantic import BaseModel
from enum import Enum
from datetime import datetime

#Tipo de movimineto: entrada o salida
class TipoMovimiento(str, Enum):
    entrada = "entrada"
    salida = "salida"

#Esqumea para productos
class ProductoBase(BaseModel):
    nombre:str
    precio: float

class ProductoCreate(ProductoBase):
    pass

class Producto(ProductoBase):
    id : int
    class Config :
        orm_mode = True

class MovimientoBase(BaseModel):
    producto_id : int
    tipo : TipoMovimiento
    cantidad : int 

class MovimientoCreate(MovimientoBase):
    pass

class Movimiento(MovimientoBase):
    id : int
    fecha: datetime
    class Config:
        orm_mode = True
