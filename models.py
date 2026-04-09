from typing import Optional
from sqlmodel import Field, Relationship, SQLModel

class AutorBase(SQLModel):
    nom: str = Field(index=True)
    nacionalitat: str
    any_naixement: Optional[int] = None

class Autor(AutorBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    llibres: list["Llibre"] = Relationship(back_populates="autor")


class AutorCreate(AutorBase):
    pass


class AutorPublic(AutorBase):
    id: int


class AutorUpdate(SQLModel):
    nom: Optional[str] = None
    nacionalitat: Optional[str] = None
    any_naixement: Optional[int] = None


#Ahora declarare el model del LLibre

class LlibreBase(SQLModel):
    titol: str = Field(index=True)
    genere: str
    any_publicacio: int
    pagines: Optional[int] = None
    autor_id: Optional[int] = Field(default=None, foreign_key="autor.id")


class Llibre(LlibreBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    autor: Optional[Autor] = Relationship(back_populates="llibres")

class LlibreCreate(LlibreBase):
    pass


class LlibrePublic(LlibreBase):
    id: int

class LlibreUpdate(SQLModel):
    titol: Optional[str] = None
    genere: Optional[str] = None
    any_publicacio: Optional[int] = None
    pagines: Optional[int] = None
    autor_id: Optional[int] = None

#AHORA MODELS CON RELACIONES

class LlibrePublicWithAutor(LlibrePublic):
    autor: Optional[AutorPublic] = None


class AutorPublicWithLlibres(AutorPublic):
    llibres: list[LlibrePublic] = []



