"""API del CMS multi-blog.

Colecciones:
  - blogs:     cada blog administrado por el CMS
  - articulos: entradas de un blog (presentación, proyecto, evento, anécdota, cuatrimestre)
  - visitas:   registro de cada visita a la portada o a un artículo (para Métricas)

Los datos se guardan en datos.json para que no se pierdan al reiniciar.
"""
import json
import os
from datetime import date, datetime
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="API CMS Multi-blog")
# Orígenes permitidos: localhost en desarrollo y, en producción, la URL del CMS
# definida en la variable de entorno FRONTEND_URL (por ejemplo https://blog-cms.vercel.app).
ORIGENES = ["http://localhost:5173", "http://127.0.0.1:5173"]
if os.getenv("FRONTEND_URL"):
    ORIGENES += [u.strip().rstrip("/") for u in os.environ["FRONTEND_URL"].split(",")]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ORIGENES,
    allow_methods=["*"],
    allow_headers=["*"],
)

CARPETA = Path(__file__).resolve().parent
ARCHIVO_DATOS = CARPETA / "datos.json"

TipoArticulo = Literal["presentacion", "proyecto", "evento", "anecdota", "cuatrimestre"]
EstadoArticulo = Literal["borrador", "revision", "publicado"]
TipoBloque = Literal["parrafo", "subtitulo", "imagen", "cita", "lista", "codigo"]


# ---------- Modelos ----------

class Blog(BaseModel):
    id: int = 0
    nombre: str
    slug: str
    descripcion: str = ""
    autor: str = ""
    color: str = "#2563eb"


class Bloque(BaseModel):
    id: str
    tipo: TipoBloque
    texto: str = ""
    url: str = ""


class Articulo(BaseModel):
    id: int = 0
    blogId: int
    tipo: TipoArticulo
    titulo: str
    resumen: str = ""
    portada: str = ""
    estado: EstadoArticulo = "borrador"
    fecha: str = ""
    etiquetas: list[str] = []
    extra: dict[str, str] = {}      # campos propios de cada tipo (ver frontend)
    bloques: list[Bloque] = []


class Visita(BaseModel):
    id: int = 0
    blogId: int
    articuloId: int | None = None   # None = visita a la portada del blog
    visitante: str                   # identificador anónimo del navegador
    fecha: str = ""                  # fecha y hora ISO
    segundos: int = 0                # tiempo de lectura (solo artículos)
    simulada: bool = False           # True si la generó simular_visitas.py


# ---------- Datos iniciales ----------

def _ejemplo(id_, tipo, titulo, resumen, extra, texto):
    return {
        "id": id_, "blogId": 1, "tipo": tipo, "titulo": titulo, "resumen": resumen,
        "portada": "", "estado": "publicado", "fecha": date.today().isoformat(),
        "etiquetas": ["ejemplo"], "extra": extra,
        "bloques": [{"id": f"b{id_}", "tipo": "parrafo", "url": "", "texto": texto}],
    }


DATOS_INICIALES = {
    "blogs": [
        {"id": 1, "nombre": "Desde Suchiapa", "slug": "desde-suchiapa",
         "descripcion": "Mi vida en Suchiapa mientras estudio Ingeniería en Desarrollo de Software en la UP Chiapas.",
         "autor": "Tu nombre", "color": "#0f766e"},
    ],
    "articulos": [
        _ejemplo(1, "presentacion", "Hola, bienvenido a mi blog",
                 "Quién soy y por qué escribo desde Suchiapa.", {},
                 "Entrada de ejemplo. Edítala desde el CMS: cuenta quién eres, por qué vives en Suchiapa y qué encontrarán aquí."),
        _ejemplo(2, "proyecto", "Mi primer proyecto", "Resumen breve del proyecto.",
                 {"tecnologias": "React, TypeScript, FastAPI", "repositorio": "", "aprendizaje": "Qué aprendí haciéndolo."},
                 "Entrada de ejemplo. Describe el problema que resolviste y cómo lo hiciste."),
        _ejemplo(3, "evento", "Evento en la universidad", "Qué pasó y por qué fui.",
                 {"fechaEvento": date.today().isoformat(), "lugar": "UP Chiapas", "categoria": "Conferencia"},
                 "Entrada de ejemplo. Cuenta qué viviste en el evento y qué te dejó."),
        _ejemplo(4, "anecdota", "Una historia del camino a la escuela", "Una anécdota corta.",
                 {}, "Entrada de ejemplo. Escribe una anécdota de tu día a día."),
        _ejemplo(5, "cuatrimestre", "Primer cuatrimestre", "Cómo empecé la carrera.",
                 {"numero": "1", "cambios": "Qué cambió en mí durante este cuatrimestre."},
                 "Entrada de ejemplo. Describe cómo fue este cuatrimestre."),
    ],
    "visitas": [],
}


# ---------- Persistencia ----------

def guardar() -> None:
    ARCHIVO_DATOS.write_text(json.dumps(db, ensure_ascii=False, indent=2), encoding="utf-8")


def cargar() -> dict:
    if ARCHIVO_DATOS.exists():
        return json.loads(ARCHIVO_DATOS.read_text(encoding="utf-8"))
    return json.loads(json.dumps(DATOS_INICIALES))


db = cargar()
db.setdefault("visitas", [])
if not ARCHIVO_DATOS.exists():
    guardar()


def siguiente_id(lista: list[dict]) -> int:
    return max((x["id"] for x in lista), default=0) + 1


def buscar(lista: list[dict], item_id: int, nombre: str) -> dict:
    for x in lista:
        if x["id"] == item_id:
            return x
    raise HTTPException(status_code=404, detail=f"{nombre} no encontrado")


# ---------- Blogs ----------

@app.get("/")
def raiz():
    return {"servicio": "API CMS Multi-blog", "documentacion": "/docs"}


@app.get("/api/blogs")
def listar_blogs():
    return db["blogs"]


@app.post("/api/blogs")
def crear_blog(blog: Blog):
    if any(b["slug"] == blog.slug for b in db["blogs"]):
        raise HTTPException(status_code=400, detail="Ya existe un blog con ese slug")
    blog.id = siguiente_id(db["blogs"])
    db["blogs"].append(blog.model_dump())
    guardar()
    return blog


@app.put("/api/blogs/{blog_id}")
def actualizar_blog(blog_id: int, blog: Blog):
    actual = buscar(db["blogs"], blog_id, "Blog")
    blog.id = blog_id
    actual.update(blog.model_dump())
    guardar()
    return actual


@app.delete("/api/blogs/{blog_id}")
def eliminar_blog(blog_id: int):
    buscar(db["blogs"], blog_id, "Blog")
    db["blogs"] = [b for b in db["blogs"] if b["id"] != blog_id]
    db["articulos"] = [a for a in db["articulos"] if a["blogId"] != blog_id]
    db["visitas"] = [v for v in db["visitas"] if v["blogId"] != blog_id]
    guardar()
    return {"eliminado": blog_id}


# ---------- Artículos ----------

@app.get("/api/blogs/{blog_id}/articulos")
def listar_articulos(blog_id: int, solo_publicados: bool = False):
    buscar(db["blogs"], blog_id, "Blog")
    lista = [a for a in db["articulos"] if a["blogId"] == blog_id]
    if solo_publicados:
        lista = [a for a in lista if a["estado"] == "publicado"]
    return sorted(lista, key=lambda a: a["fecha"], reverse=True)


@app.post("/api/articulos")
def crear_articulo(articulo: Articulo):
    buscar(db["blogs"], articulo.blogId, "Blog")
    articulo.id = siguiente_id(db["articulos"])
    if not articulo.fecha:
        articulo.fecha = date.today().isoformat()
    db["articulos"].append(articulo.model_dump())
    guardar()
    return articulo


@app.put("/api/articulos/{articulo_id}")
def actualizar_articulo(articulo_id: int, articulo: Articulo):
    actual = buscar(db["articulos"], articulo_id, "Artículo")
    articulo.id = articulo_id
    actual.update(articulo.model_dump())
    guardar()
    return actual


@app.delete("/api/articulos/{articulo_id}")
def eliminar_articulo(articulo_id: int):
    buscar(db["articulos"], articulo_id, "Artículo")
    db["articulos"] = [a for a in db["articulos"] if a["id"] != articulo_id]
    guardar()
    return {"eliminado": articulo_id}


# ---------- Visitas (Métricas) ----------

def _normalizar_visita(v: Visita, siguiente: int) -> dict:
    v.id = siguiente
    if not v.fecha:
        v.fecha = datetime.now().isoformat(timespec="seconds")
    v.segundos = max(0, min(v.segundos, 3600))   # máximo una hora por lectura
    return v.model_dump()


@app.get("/api/visitas")
def listar_visitas(blog_id: int | None = None):
    if blog_id is None:
        return db["visitas"]
    return [v for v in db["visitas"] if v["blogId"] == blog_id]


@app.post("/api/visitas")
def registrar_visita(visita: Visita):
    buscar(db["blogs"], visita.blogId, "Blog")
    registro = _normalizar_visita(visita, siguiente_id(db["visitas"]))
    db["visitas"].append(registro)
    guardar()
    return registro


@app.post("/api/visitas/lote")
def registrar_lote(visitas: list[Visita]):
    siguiente = siguiente_id(db["visitas"])
    for i, v in enumerate(visitas):
        db["visitas"].append(_normalizar_visita(v, siguiente + i))
    guardar()
    return {"registradas": len(visitas)}


@app.delete("/api/visitas")
def borrar_visitas(solo_simuladas: bool = True):
    antes = len(db["visitas"])
    db["visitas"] = [v for v in db["visitas"] if solo_simuladas and not v.get("simulada")]
    guardar()
    return {"eliminadas": antes - len(db["visitas"])}
