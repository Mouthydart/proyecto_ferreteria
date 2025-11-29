from sqlalchemy.orm import Session
from sqlalchemy import func
from models import Producto, Movimiento, TipoMovimiento
import schemas


#crear un nuevo producto
def crear_producto(db: Session, producto: schemas.ProductoCreate):
    db_producto = Producto(**producto.dict())
    db.add(db_producto)
    db.commit()
    db.refresh(db_producto)
    return db_producto

#listar los productos
def listar_productos(db:Session):
    return db.query(Producto).all()

#obtener el stock de un producto
def obtener_stock(db: Session, producto_id: int):
    entradas = db.query(func.sum(Movimiento.cantidad)).filter(
        Movimiento.producto_id == producto_id,
        Movimiento.tipo == TipoMovimiento.entrada
    ).scalar() or 0

    salidas = db.query(func.sum(Movimiento.cantidad)).filter(
        Movimiento.producto_id == producto_id,
        Movimiento.tipo == TipoMovimiento.salida
    ).scalar() or 0

    return entradas - salidas

#crear un movimiento (entrada o salida)
def crear_movimiento(db: Session, mov: schemas.MovimientoCreate):
    #validar stock si es salida
    if mov.tipo == TipoMovimiento.salida:
        stock = obtener_stock(db, mov.producto_id)
        if mov.cantidad > stock:
            raise ValueError(f"Stock insuficiente (disponible {stock})")
        
    db_mov = Movimiento(**mov.dict())
    db.add(db_mov)
    db.commit()
    db.refresh(db_mov)
    return db_mov