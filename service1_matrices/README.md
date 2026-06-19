# Service 1 — Calculs Matriciels

API REST Flask pour effectuer des opérations mathématiques sur des matrices.
Port : **5001**

## Installation

```bash
cd service1_matrices
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## Routes disponibles

### POST /matrices/add
Additionne deux matrices de mêmes dimensions.

**Corps JSON :**
```json
{"A": [[1,2],[3,4]], "B": [[5,6],[7,8]]}
```
**Réponse :** `{"operation": "addition", "resultat": [[6.0,8.0],[10.0,12.0]]}`

### POST /matrices/multiply
Multiplie deux matrices (colonnes A = lignes B).

**Corps JSON :**
```json
{"A": [[1,2],[3,4]], "B": [[5,6],[7,8]]}
```

### POST /matrices/transpose
Transpose une matrice.

**Corps JSON :**
```json
{"A": [[1,2,3],[4,5,6]]}
```

### POST /matrices/determinant
Calcule le déterminant (matrice carrée uniquement).

**Corps JSON :**
```json
{"A": [[1,2],[3,4]]}
```

### POST /matrices/inverse
Calcule l'inverse (matrice carrée non singulière uniquement).

**Corps JSON :**
```json
{"A": [[1,2],[3,4]]}
```

## Tests

Lancer les tests Python (Flask doit tourner dans un autre terminal) :
```bash
python test_client.py
```

Ouvrir `test_client.html` dans un navigateur pour les tests visuels.