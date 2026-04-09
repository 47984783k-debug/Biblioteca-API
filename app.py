from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Session, select

from database import create_db_and_tables, get_session
from models import (
    Autor, AutorCreate, AutorPublic, AutorPublicWithLlibres, AutorUpdate,
    Llibre, LlibreCreate, LlibrePublic, LlibrePublicWithAutor, LlibreUpdate,
)
from models import (
    Autor, AutorCreate, AutorPublic, AutorPublicWithLlibres, AutorUpdate,
    Llibre, LlibreCreate, LlibrePublic, LlibrePublicWithAutor, LlibreUpdate,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(
    title="Biblioteca API",
    description="API CRUD per gestionar Autors i Llibres",
    version="1.0.0",
    lifespan=lifespan,
)

# Endpoint 1 - Crear autor
@app.post("/autors/", response_model=AutorPublic, status_code=201)
def create_autor(autor: AutorCreate, session: Session = Depends(get_session)):
    db_autor = Autor.model_validate(autor)
    session.add(db_autor)
    session.commit()
    session.refresh(db_autor)
    return db_autor


# Endpoint 2 - Llistar autors
@app.get("/autors/", response_model=list[AutorPublic])
def read_autors(
    offset: int = 0,
    limit: int = Query(default=100, le=100),
    session: Session = Depends(get_session)
):
    autors = session.exec(select(Autor).offset(offset).limit(limit)).all()
    return autors


# Endpoint 3 - Obtenir autor per id
@app.get("/autors/{autor_id}", response_model=AutorPublicWithLlibres)
def read_autor(autor_id: int, session: Session = Depends(get_session)):
    autor = session.get(Autor, autor_id)
    if not autor:
        raise HTTPException(status_code=404, detail="Autor no trobat")
    return autor


# Endpoint 4 - Actualitzar autor
@app.patch("/autors/{autor_id}", response_model=AutorPublic)
def update_autor(autor_id: int, autor: AutorUpdate, session: Session = Depends(get_session)):
    db_autor = session.get(Autor, autor_id)
    if not db_autor:
        raise HTTPException(status_code=404, detail="Autor no trobat")
    autor_data = autor.model_dump(exclude_unset=True)
    db_autor.sqlmodel_update(autor_data)
    session.add(db_autor)
    session.commit()
    session.refresh(db_autor)
    return db_autor


# Endpoint 5 - Eliminar autor
@app.delete("/autors/{autor_id}")
def delete_autor(autor_id: int, session: Session = Depends(get_session)):
    autor = session.get(Autor, autor_id)
    if not autor:
        raise HTTPException(status_code=404, detail="Autor no trobat")
    session.delete(autor)
    session.commit()
    return {"ok": True, "missatge": f"Autor {autor_id} eliminat"}


# Endpoint 6 - Crear llibre
@app.post("/llibres/", response_model=LlibrePublic, status_code=201)
def create_llibre(llibre: LlibreCreate, session: Session = Depends(get_session)):
    if llibre.autor_id is not None:
        autor = session.get(Autor, llibre.autor_id)
        if not autor:
            raise HTTPException(status_code=404, detail="Autor no trobat")
    db_llibre = Llibre.model_validate(llibre)
    session.add(db_llibre)
    session.commit()
    session.refresh(db_llibre)
    return db_llibre


# Endpoint 7 - Llistar llibres
@app.get("/llibres/", response_model=list[LlibrePublic])
def read_llibres(
    offset: int = 0,
    limit: int = Query(default=100, le=100),
    session: Session = Depends(get_session)
):
    llibres = session.exec(select(Llibre).offset(offset).limit(limit)).all()
    return llibres


# Endpoint 8 - Obtenir llibre per id
@app.get("/llibres/{llibre_id}", response_model=LlibrePublicWithAutor)
def read_llibre(llibre_id: int, session: Session = Depends(get_session)):
    llibre = session.get(Llibre, llibre_id)
    if not llibre:
        raise HTTPException(status_code=404, detail="Llibre no trobat")
    return llibre


# Endpoint 9 - Actualitzar llibre
@app.patch("/llibres/{llibre_id}", response_model=LlibrePublic)
def update_llibre(llibre_id: int, llibre: LlibreUpdate, session: Session = Depends(get_session)):
    db_llibre = session.get(Llibre, llibre_id)
    if not db_llibre:
        raise HTTPException(status_code=404, detail="Llibre no trobat")
    llibre_data = llibre.model_dump(exclude_unset=True)
    db_llibre.sqlmodel_update(llibre_data)
    session.add(db_llibre)
    session.commit()
    session.refresh(db_llibre)
    return db_llibre


# Endpoint 10 - Eliminar llibre
@app.delete("/llibres/{llibre_id}")
def delete_llibre(llibre_id: int, session: Session = Depends(get_session)):
    llibre = session.get(Llibre, llibre_id)
    if not llibre:
        raise HTTPException(status_code=404, detail="Llibre no trobat")
    session.delete(llibre)
    session.commit()
    return {"ok": True, "missatge": f"Llibre {llibre_id} eliminat"}