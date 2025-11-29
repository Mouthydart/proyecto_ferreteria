from sqlalchemy import Column, Integer, String, Float, Enum, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
import enum
from database import Base


# Definimos el tipo de movimiento
class TipoMovimiento(str, enum.Enum):
    entrada = "entrada"
    salida = "salida"


# Tabla de productos
class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True)
    precio = Column(Float, default=0.0)

    # Relación con movimientos
    movimientos = relationship("Movimiento", back_populates="producto")


# Tabla movimientos (entradas y salidas)
class Movimiento(Base):
    __tablename__ = "movimientos"

    id = Column(Integer, primary_key=True, index=True)
    producto_id = Column(Integer, ForeignKey("productos.id"))
    tipo = Column(Enum(TipoMovimiento))
    cantidad = Column(Integer)
    fecha = Column(DateTime, server_default=func.now())

    # Relación inversa al producto
    producto = relationship("Producto", back_populates="movimientos")

