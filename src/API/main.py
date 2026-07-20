"""
API: Catálogo de la tienda gamer
Alumno: Cristóbal Exequiel Delgado Bahamonde  ·  Sección: C1  ·  Tema 32: Tienda gamer
Proyecto EV3 (UA3) — API asignada por el docente.

Ejecutar:
    pip install -r requirements.txt
    uvicorn main:app --host 0.0.0.0 --port 8000

Endpoint principal:  GET /api/productos
Documentación:       http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API Catálogo de la tienda gamer")

# CORS abierto para que el frontend (React/Vite) pueda consumir la API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# "Base de datos" en memoria (arreglo de objetos).
DATOS = [{'id': 1,
  'nombre': 'Teclado mecánico',
  'descripcion': 'Switches RGB',
  'categoria': 'Periféricos',
  'precio': 39990,
  'disponible': True,
  'imagen': 'https://placehold.co/400x300?text=Teclado+mecánico'},
 {'id': 2,
  'nombre': 'Mouse gamer',
  'descripcion': '16000 DPI',
  'categoria': 'Periféricos',
  'precio': 24990,
  'disponible': True,
  'imagen': 'https://placehold.co/400x300?text=Mouse+gamer'},
 {'id': 3,
  'nombre': 'Audífonos 7.1',
  'descripcion': 'Sonido envolvente',
  'categoria': 'Audio',
  'precio': 34990,
  'disponible': True,
  'imagen': 'https://placehold.co/400x300?text=Audífonos+7.1'},
 {'id': 4,
  'nombre': 'Silla gamer',
  'descripcion': 'Ergonómica reclinable',
  'categoria': 'Mobiliario',
  'precio': 129990,
  'disponible': True,
  'imagen': 'https://placehold.co/400x300?text=Silla+gamer'},
 {'id': 5,
  'nombre': 'Monitor 144Hz',
  'descripcion': '27 pulgadas',
  'categoria': 'Pantallas',
  'precio': 199990,
  'disponible': False,
  'imagen': 'https://placehold.co/400x300?text=Monitor+144Hz'}]


@app.get("/")
def inicio():
    return {
        "mensaje": "API Catálogo de la tienda gamer",
        "endpoint": "GET /api/productos",
        "docs": "/docs",
    }


@app.get("/api/productos")
def listar():
    """Devuelve el JSON con todos los registros."""
    return {"total": len(DATOS), "productos": DATOS}


@app.get("/api/productos/{item_id}")
def obtener(item_id: int):
    """Devuelve un registro por su id (404 si no existe)."""
    for item in DATOS:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail="No encontrado")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
