from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import schemas
import crud
from database import SessionLocal, engine
import models
from fastapi.middleware.cors import CORSMiddleware

#crear las tablas de las bases de datos(si no existen)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventario Ferreteria")

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite cualquier origen
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#Dependencia para obtener la sesion de BD
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Rutas de productos ---

@app.post("/productos/", response_model=schemas.Producto)
def crear_producto(producto: schemas.ProductoCreate, db:Session = Depends(get_db)):
    return crud.crear_producto(db, producto)

@app.get("/productos/", response_model=list[schemas.Producto])
def listar_productos(db: Session = Depends(get_db)):
    return crud.listar_productos(db)

@app.get("/productos/{producto_id}/stock")
def obtener_stock(producto_id: int, db: Session = Depends(get_db)):
    stock = crud.obtener_stock(db, producto_id)
    return {"producto_id": producto_id, "stock": stock}

# --- RUTAS DE MOVIMIENTOS ---

@app.post("/movimientos/", response_model=schemas.Movimiento)
def crear_movimiento(mov: schemas.MovimientoCreate, db: Session = Depends(get_db)):
    try:
        return crud.crear_movimiento(db, mov)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/movimientos/", response_model=list[schemas.Movimiento])
def listar_movimiento(db: Session = Depends(get_db)):
    return db.query(models.Movimiento).all()