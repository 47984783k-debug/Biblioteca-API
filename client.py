import requests

BASE_URL = "http://127.0.0.1:8000"

def separador(titol):
    print(f"\n{'═' * 55}")
    print(f"  {titol}")
    print(f"{'═' * 55}")

# Endpoint 1 - Crear autor
def test_crear_autor():
    separador("ENDPOINT 1 — Crear Autor")
    dades = {"nom": "Miguel de Cervantes", "nacionalitat": "Espanyola", "any_naixement": 1547}
    r = requests.post(f"{BASE_URL}/autors/", json=dades)
    print(f"Status: {r.status_code}")
    print(f"Resposta: {r.json()}")
    return r.json().get("id")


# Endpoint 2 - Llistar autors
def test_llistar_autors():
    separador("ENDPOINT 2 — Llistar Autors")
    r = requests.get(f"{BASE_URL}/autors/")
    print(f"Status: {r.status_code}")
    for a in r.json():
        print(f"  [{a['id']}] {a['nom']}")

# Endpoint 3 - Obtenir autor per id
def test_obtenir_autor(autor_id):
    separador(f"ENDPOINT 3 — Obtenir Autor id={autor_id}")
    r = requests.get(f"{BASE_URL}/autors/{autor_id}")
    print(f"Status: {r.status_code}")
    dades = r.json()
    print(f"Nom: {dades.get('nom')}")
    print(f"Llibres: {len(dades.get('llibres', []))}")


# Endpoint 4 - Actualitzar autor
def test_actualitzar_autor(autor_id):
    separador(f"ENDPOINT 4 — Actualitzar Autor id={autor_id}")
    r = requests.patch(f"{BASE_URL}/autors/{autor_id}", json={"nacionalitat": "Castellana"})
    print(f"Status: {r.status_code}")
    print(f"Resposta: {r.json()}")


# Endpoint 5 - Eliminar autor
def test_eliminar_autor(autor_id):
    separador(f"ENDPOINT 5 — Eliminar Autor id={autor_id}")
    r = requests.delete(f"{BASE_URL}/autors/{autor_id}")
    print(f"Status: {r.status_code}")
    print(f"Resposta: {r.json()}")


# Endpoint 6 - Crear llibre
def test_crear_llibre(autor_id):
    separador("ENDPOINT 6 — Crear Llibre")
    dades = {"titol": "Don Quijote", "genere": "Novel·la", "any_publicacio": 1605, "pagines": 863, "autor_id": autor_id}
    r = requests.post(f"{BASE_URL}/llibres/", json=dades)
    print(f"Status: {r.status_code}")
    print(f"Resposta: {r.json()}")
    return r.json().get("id")


# Endpoint 7 - Llistar llibres
def test_llistar_llibres():
    separador("ENDPOINT 7 — Llistar Llibres")
    r = requests.get(f"{BASE_URL}/llibres/")
    print(f"Status: {r.status_code}")
    for ll in r.json():
        print(f"  [{ll['id']}] {ll['titol']}")


# Endpoint 8 - Obtenir llibre per id
def test_obtenir_llibre(llibre_id):
    separador(f"ENDPOINT 8 — Obtenir Llibre id={llibre_id}")
    r = requests.get(f"{BASE_URL}/llibres/{llibre_id}")
    print(f"Status: {r.status_code}")
    dades = r.json()
    print(f"Títol: {dades.get('titol')}")
    autor = dades.get("autor")
    if autor:
        print(f"Autor: {autor.get('nom')}")


# Endpoint 9 - Actualitzar llibre
def test_actualitzar_llibre(llibre_id):
    separador(f"ENDPOINT 9 — Actualitzar Llibre id={llibre_id}")
    r = requests.patch(f"{BASE_URL}/llibres/{llibre_id}", json={"pagines": 900})
    print(f"Status: {r.status_code}")
    print(f"Resposta: {r.json()}")


# Endpoint 10 - Eliminar llibre
def test_eliminar_llibre(llibre_id):
    separador(f"ENDPOINT 10 — Eliminar Llibre id={llibre_id}")
    r = requests.delete(f"{BASE_URL}/llibres/{llibre_id}")
    print(f"Status: {r.status_code}")
    print(f"Resposta: {r.json()}")


if __name__ == "_main_":
    print("Iniciant proves del client...")

    nou_autor_id = test_crear_autor()
    test_llistar_autors()
    test_obtenir_autor(1)
    test_actualitzar_autor(nou_autor_id)

    nou_llibre_id = test_crear_llibre(nou_autor_id)
    test_llistar_llibres()
    test_obtenir_llibre(nou_llibre_id)
    test_actualitzar_llibre(nou_llibre_id)
    test_eliminar_llibre(nou_llibre_id)
    test_eliminar_autor(nou_autor_id)

    print("\nTotes les proves completades!")

