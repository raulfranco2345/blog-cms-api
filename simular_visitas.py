"""Genera visitas de demostración para el panel de Métricas.

Sirve para presentar el CMS cuando el blog todavía no tiene lectores reales.
Las visitas quedan marcadas como "simuladas" y se pueden borrar en cualquier momento.

Uso (con el backend encendido en el puerto 8001):
    python simular_visitas.py            -> genera visitas del último año
    python simular_visitas.py --borrar   -> elimina solo las visitas simuladas
"""
import json
import random
import sys
import urllib.request
from datetime import datetime, timedelta

API = "http://localhost:8001/api"
DIAS = 365
VISITANTES = 420          # personas distintas simuladas
LECTURAS_BASE = 2200      # lecturas de artículos en todo el año

# Segundos de lectura aproximados (mínimo, máximo) por tipo de artículo
TIEMPO_POR_TIPO = {
    "presentacion": (40, 150),
    "proyecto": (70, 300),
    "evento": (35, 160),
    "anecdota": (90, 360),
    "cuatrimestre": (80, 320),
}
# Qué tan atractiva es cada sección (más alto = más lecturas)
PESO_POR_TIPO = {"presentacion": 2.2, "proyecto": 1.6, "evento": 0.9, "anecdota": 1.5, "cuatrimestre": 1.2}


def peticion(metodo, ruta, datos=None):
    cuerpo = json.dumps(datos).encode("utf-8") if datos is not None else None
    req = urllib.request.Request(
        f"{API}{ruta}", data=cuerpo, method=metodo,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as res:
        return json.loads(res.read().decode("utf-8"))


def fecha_aleatoria(ahora):
    """Más visitas en los meses recientes y entre semana, como un blog que va creciendo."""
    while True:
        dias_atras = random.randint(0, DIAS - 1)
        crecimiento = 1 - dias_atras / DIAS * 0.7          # el pasado tiene ~30% del tráfico actual
        fecha = ahora - timedelta(days=dias_atras, hours=random.randint(7, 23), minutes=random.randint(0, 59))
        fin_de_semana = 0.65 if fecha.weekday() >= 5 else 1.0
        if random.random() < crecimiento * fin_de_semana:
            return fecha


def main():
    if "--borrar" in sys.argv:
        r = peticion("DELETE", "/visitas?solo_simuladas=true")
        print(f"Visitas simuladas eliminadas: {r['eliminadas']}")
        return

    random.seed()
    ahora = datetime.now()
    visitantes = [f"sim-{i:04d}" for i in range(VISITANTES)]
    lote = []

    for blog in peticion("GET", "/blogs"):
        articulos = peticion("GET", f"/blogs/{blog['id']}/articulos?solo_publicados=true")
        if not articulos:
            continue
        pesos = [PESO_POR_TIPO.get(a["tipo"], 1) * random.uniform(0.6, 1.5) for a in articulos]
        # El blog principal recibe más tráfico; los demás, una fracción distinta cada uno
        escala = 1.0 if blog["slug"] == "desde-suchiapa" else random.uniform(0.3, 0.7)

        for _ in range(int(LECTURAS_BASE * escala)):
            art = random.choices(articulos, weights=pesos)[0]
            fecha = fecha_aleatoria(ahora)
            visitante = random.choice(visitantes)
            minimo, maximo = TIEMPO_POR_TIPO.get(art["tipo"], (40, 200))
            # Casi siempre se entra primero a la portada
            if random.random() < 0.55:
                lote.append({"blogId": blog["id"], "articuloId": None, "visitante": visitante,
                             "fecha": (fecha - timedelta(minutes=1)).isoformat(timespec="seconds"),
                             "segundos": 0, "simulada": True})
            lote.append({"blogId": blog["id"], "articuloId": art["id"], "visitante": visitante,
                         "fecha": fecha.isoformat(timespec="seconds"),
                         "segundos": random.randint(minimo, maximo), "simulada": True})

    for i in range(0, len(lote), 1000):
        peticion("POST", "/visitas/lote", lote[i:i + 1000])
    print(f"Visitas simuladas creadas: {len(lote)}")
    print("Abre la sección Métricas del CMS. Para borrarlas: python simular_visitas.py --borrar")


if __name__ == "__main__":
    try:
        main()
    except OSError:
        print("No se pudo conectar con la API. ¿Está encendido el backend en el puerto 8001?")
