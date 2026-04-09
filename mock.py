import os
from sqlmodel import Session
from database import engine, create_db_and_tables
from models import Autor, Llibre


def init_db():
    os.makedirs("db", exist_ok=True)
    create_db_and_tables()
    print("Taules creades!")

    with Session(engine) as session:

        autor1 = Autor(nom="Gabriel García Márquez", nacionalitat="Colombiana", any_naixement=1927)
        autor2 = Autor(nom="George Orwell", nacionalitat="Britànica", any_naixement=1903)
        autor3 = Autor(nom="J.K. Rowling", nacionalitat="Britànica", any_naixement=1965)

        session.add_all([autor1, autor2, autor3])
        session.commit()
        session.refresh(autor1)
        session.refresh(autor2)
        session.refresh(autor3)

        print(f"Autor creat: {autor1.nom} (id={autor1.id})")
        print(f"Autor creat: {autor2.nom} (id={autor2.id})")
        print(f"Autor creat: {autor3.nom} (id={autor3.id})")

        llibres = [
            Llibre(titol="Cien años de soledad", genere="Novel·la", any_publicacio=1967, pagines=471,
                   autor_id=autor1.id),
            Llibre(titol="El amor en los tiempos del cólera", genere="Novel·la", any_publicacio=1985, pagines=348,
                   autor_id=autor1.id),
            Llibre(titol="1984", genere="Distopia", any_publicacio=1949, pagines=328, autor_id=autor2.id),
            Llibre(titol="Rebelión en la granja", genere="Sàtira", any_publicacio=1945, pagines=112,
                   autor_id=autor2.id),
            Llibre(titol="Harry Potter i la pedra filosofal", genere="Fantasia", any_publicacio=1997, pagines=223,
                   autor_id=autor3.id),
            Llibre(titol="Harry Potter i la cambra secreta", genere="Fantasia", any_publicacio=1998, pagines=251,
                   autor_id=autor3.id)  # Asegúrate de cerrar bien el paréntesis
        ]

        session.add_all(llibres)
        session.commit()

    for ll in llibres:
        session.refresh(ll)
    print(f"Llibre creat: '{ll.titol}' (id={ll.id})")

    print("\nBase de dades inicialitzada!")

    if __name__ == "__main__":
        init_db()