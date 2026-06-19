import requests
import json

BASE = "http://localhost:5001"

def afficher(titre, reponse):
    print(f"\n{'='*50}")
    print(f"TEST : {titre}")
    print(f"Statut HTTP : {reponse.status_code}")
    print(f"Réponse     : {json.dumps(reponse.json(), indent=2, ensure_ascii=False)}")

# ── Test 1 : Addition ───────────────────────────────────────
def test_addition():
    r = requests.post(f"{BASE}/matrices/add", json={
        "A": [[1, 2], [3, 4]],
        "B": [[5, 6], [7, 8]]
    })
    afficher("Addition [[1,2],[3,4]] + [[5,6],[7,8]]", r)
    assert r.status_code == 200
    assert r.json()["resultat"] == [[6.0, 8.0], [10.0, 12.0]]
    print("✅ Test addition réussi !")

# ── Test 2 : Multiplication ─────────────────────────────────
def test_multiplication():
    r = requests.post(f"{BASE}/matrices/multiply", json={
        "A": [[1, 2], [3, 4]],
        "B": [[5, 6], [7, 8]]
    })
    afficher("Multiplication [[1,2],[3,4]] x [[5,6],[7,8]]", r)
    assert r.status_code == 200
    assert r.json()["resultat"] == [[19.0, 22.0], [43.0, 50.0]]
    print("✅ Test multiplication réussi !")

# ── Test 3 : Transposition ──────────────────────────────────
def test_transposition():
    r = requests.post(f"{BASE}/matrices/transpose", json={
        "A": [[1, 2, 3], [4, 5, 6]]
    })
    afficher("Transposition [[1,2,3],[4,5,6]]", r)
    assert r.status_code == 200
    assert r.json()["resultat"] == [[1.0, 4.0], [2.0, 5.0], [3.0, 6.0]]
    print("✅ Test transposition réussi !")

# ── Test 4 : Déterminant ────────────────────────────────────
def test_determinant():
    r = requests.post(f"{BASE}/matrices/determinant", json={
        "A": [[1, 2], [3, 4]]
    })
    afficher("Déterminant [[1,2],[3,4]]", r)
    assert r.status_code == 200
    assert r.json()["resultat"] == -2.0
    print("✅ Test déterminant réussi !")

# ── Test 5 : Inverse ────────────────────────────────────────
def test_inverse():
    r = requests.post(f"{BASE}/matrices/inverse", json={
        "A": [[1, 2], [3, 4]]
    })
    afficher("Inverse [[1,2],[3,4]]", r)
    assert r.status_code == 200
    print("✅ Test inverse réussi !")

# ── Test 6 : Erreur matrice singulière ──────────────────────
def test_matrice_singuliere():
    r = requests.post(f"{BASE}/matrices/inverse", json={
        "A": [[1, 2], [2, 4]]
    })
    afficher("Erreur — Matrice singulière [[1,2],[2,4]]", r)
    assert r.status_code == 400
    assert "erreur" in r.json()
    print("✅ Test erreur matrice singulière réussi !")

# ── Lancement de tous les tests ─────────────────────────────
if __name__ == "__main__":
    print("🚀 Lancement des tests du Service 1...")
    test_addition()
    test_multiplication()
    test_transposition()
    test_determinant()
    test_inverse()
    test_matrice_singuliere()
    print(f"\n{'='*50}")
    print("🎉 Tous les tests sont passés avec succès !")