"""Carga la línea del tiempo "Mi vida en la carrera" (cuatrimestres 1 a 4).

Uso (con el backend encendido en el puerto 8001):
    python cargar_cuatrimestres.py

- Si ya existe un cuatrimestre con el mismo número, lo actualiza (no lo duplica).
- Todos quedan publicados.
"""
import json
import urllib.request
from datetime import date

API = "http://localhost:8001/api"
BLOG_SLUG = "desde-suchiapa"

CUATRIMESTRES = [
    {
        "numero": "1",
        "titulo": "Primer cuatrimestre",
        "resumen": "Los cimientos de la lógica y la adaptación a la vida universitaria.",
        "cambios": "Pasé de ver la tecnología como un simple usuario a entender cómo piensa una computadora. "
                   "Aprendí a estructurar ideas con lógica y a organizar mis tiempos entre traslados y entregas.",
        "parrafos": [
            "El arranque en Ingeniería en Desarrollo de Software fue un choque de realidad necesario. Todo "
            "empezó con algoritmos básicos, pseudocódigo en PSeInt y los fundamentos de la programación.",
            "Fue una etapa de mucha disciplina: acostumbrarme al ritmo de la Politécnica en Suchiapa y construir "
            "las bases matemáticas y lógicas que hoy sostienen todo lo que programo.",
        ],
        "etiquetas": ["primer cuatrimestre", "fundamentos", "lógica", "UP Chiapas"],
    },
    {
        "numero": "2",
        "titulo": "Segundo cuatrimestre",
        "resumen": "De la teoría a la consola: el salto a C++ y la estadística aplicada.",
        "cambios": "Perdí el miedo a equivocarme al compilar y entendí que los datos cuentan historias si sabes "
                   "analizarlos. Dejé de buscar soluciones rápidas y empecé a diseñar programas modulares y ordenados.",
        "parrafos": [
            "Aquí la exigencia subió de nivel. Me metí de lleno a programar en C++ con Dev-C++, desde estructuras "
            "de datos hasta un sistema modular de consola para gestión de inventario y manufactura.",
            "Al mismo tiempo descubrí mi gusto por el análisis de datos: diseñé encuestas sobre la vida "
            "universitaria, redacté reportes estadísticos en LaTeX con Overleaf y empecé a explorar la "
            "probabilidad bayesiana. Ahí entendí que el software y los datos son mi camino.",
        ],
        "etiquetas": ["segundo cuatrimestre", "C++", "estadística", "LaTeX", "datos"],
    },
    {
        "numero": "3",
        "titulo": "Tercer cuatrimestre",
        "resumen": "Interfaces gráficas, redes, la nube y mis primeros proyectos integradores.",
        "cambios": "Dejé de pensar en código aislado y empecé a pensar en sistemas completos, usuarios reales e "
                   "infraestructura. Aprendí a trabajar en equipo bajo presión, a configurar servidores y a "
                   "defender mis decisiones técnicas con criterio propio.",
        "parrafos": [
            "Este cuatrimestre fue un salto grande en complejidad. Di el paso a las interfaces visuales con Java "
            "Swing, creando la app de escritorio Cafetería UP, y diseñé DevMatch, una plataforma para conectar "
            "talento de software dentro de la universidad.",
            "También me metí a fondo en infraestructura: configuré redes en Packet Tracer, levanté un clúster de "
            "cómputo paralelo entre varias PC con MPI, monté servidores en AWS EC2 con Nginx y obtuve mi "
            "certificación de Cisco en sistemas operativos. Además empecé a usar Python con Streamlit para "
            "análisis estadístico.",
        ],
        "etiquetas": ["tercer cuatrimestre", "Java", "redes", "AWS", "DevMatch", "Python"],
    },
    {
        "numero": "4",
        "titulo": "Cuarto cuatrimestre",
        "resumen": "Desarrollo web moderno, APIs, apps móviles y arquitectura de software.",
        "cambios": "Ahora construyo pensando en arquitectura, experiencia de usuario y escalabilidad. Me volví "
                   "más autodidacta: prototipo antes de programar, separo el frontend del backend y aplico "
                   "patrones como MVVM.",
        "parrafos": [
            "En esta etapa ya no solo hago tareas, construyo productos. Pasé al desarrollo web y móvil: consumo "
            "APIs asíncronas con JavaScript, construyo backends con Python, FastAPI y Pydantic (el mismo motor "
            "detrás de este blog) y diseño prototipos interactivos en Figma.",
            "También desarrollo aplicaciones Android nativas con Kotlin, Jetpack Compose y arquitectura MVVM, "
            "como GastoU, una app de control de gastos pensada para estudiantes foráneos. Es el cuatrimestre "
            "donde todo lo aprendido empezó a conectarse.",
        ],
        "etiquetas": ["cuarto cuatrimestre", "FastAPI", "Kotlin", "Jetpack Compose", "Figma", "full stack"],
    },
]


def peticion(metodo, ruta, datos=None):
    cuerpo = json.dumps(datos).encode("utf-8") if datos is not None else None
    req = urllib.request.Request(
        f"{API}{ruta}", data=cuerpo, method=metodo,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as res:
        return json.loads(res.read().decode("utf-8"))


def main():
    blog = next((b for b in peticion("GET", "/blogs") if b["slug"] == BLOG_SLUG), None)
    if blog is None:
        print(f"No encontré el blog con slug '{BLOG_SLUG}'.")
        return

    existentes = {
        a["extra"].get("numero"): a
        for a in peticion("GET", f"/blogs/{blog['id']}/articulos")
        if a["tipo"] == "cuatrimestre"
    }

    for c in CUATRIMESTRES:
        articulo = {
            "blogId": blog["id"],
            "tipo": "cuatrimestre",
            "titulo": c["titulo"],
            "resumen": c["resumen"],
            "portada": "",
            "estado": "publicado",
            "fecha": date.today().isoformat(),
            "etiquetas": c["etiquetas"],
            "extra": {"numero": c["numero"], "cambios": c["cambios"]},
            "bloques": [
                {"id": f"cuatri{c['numero']}_{i}", "tipo": "parrafo", "texto": t, "url": ""}
                for i, t in enumerate(c["parrafos"])
            ],
        }
        actual = existentes.get(c["numero"])
        if actual:
            articulo["fecha"] = actual["fecha"]
            peticion("PUT", f"/articulos/{actual['id']}", articulo)
            print(f"Actualizado: {c['titulo']}")
        else:
            peticion("POST", "/articulos", articulo)
            print(f"Creado: {c['titulo']}")

    print("Listo. Recarga la Vista pública con Ctrl + Shift + R.")


if __name__ == "__main__":
    try:
        main()
    except OSError:
        print("No se pudo conectar con la API. ¿Está encendido el backend en el puerto 8001?")
