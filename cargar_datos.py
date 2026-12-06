"""Carga proyectos y eventos al blog usando la API (sin escribirlos a mano).

Uso (con el backend encendido en el puerto 8001):
    python cargar_datos.py

- Si un artículo con el mismo título ya existe, no lo duplica.
- Elimina las entradas de ejemplo de proyecto, evento y anécdota.
- Las anécdotas se crean como BORRADOR para que las revises antes de publicarlas.
"""
import json
import urllib.request

API = "http://localhost:8001/api"
BLOG_SLUG = "desde-suchiapa"
EJEMPLOS_A_BORRAR = {"Mi primer proyecto", "Evento en la universidad", "Una historia del camino a la escuela"}


def peticion(metodo, ruta, datos=None):
    cuerpo = json.dumps(datos).encode("utf-8") if datos is not None else None
    req = urllib.request.Request(
        f"{API}{ruta}", data=cuerpo, method=metodo,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as res:
        return json.loads(res.read().decode("utf-8"))


def parrafo(n, texto):
    return {"id": f"auto_{n}", "tipo": "parrafo", "texto": texto, "url": ""}


PROYECTOS = [
    {
        "titulo": "Software de gestión de productos",
        "resumen": "Plataforma para cafeterías que automatiza el control de inventario en tiempo real.",
        "etiquetas": ["proyecto", "inventario"],
        "extra": {
            "tecnologias": "JavaScript, Base de datos, HTML5",
            "repositorio": "",
            "aprendizaje": "Escribe aquí qué aprendiste en este proyecto.",
        },
        "texto": "Plataforma para cafeterías que automatiza el control de inventario en tiempo real, "
                 "registro de mermas, alertas de stock mínimo y emisión de reportes diarios para "
                 "optimizar compras y reducir pérdidas de insumos.",
    },
    {
        "titulo": "DevMatch",
        "resumen": "Plataforma de emparejamiento inteligente de equipos para estudiantes universitarios.",
        "etiquetas": ["proyecto", "plataforma académica"],
        "extra": {
            "tecnologias": "JavaScript, Base de datos, HTML5",
            "repositorio": "",
            "aprendizaje": "Escribe aquí qué aprendiste en este proyecto.",
        },
        "texto": "Plataforma de emparejamiento inteligente de equipos para estudiantes universitarios. "
                 "Conecta perfiles según afinidad técnica, roles complementarios (Frontend, Backend, DevOps) "
                 "y disponibilidad horaria para hackathons y proyectos finales.",
    },
    {
        "titulo": "Portafolio web con panel CMS",
        "resumen": "Sitio personal con mi stack, proyectos, eventos y certificaciones, administrable desde un panel.",
        "etiquetas": ["proyecto", "web", "personal"],
        "extra": {
            "tecnologias": "HTML5, CSS, JavaScript, Python, FastAPI",
            "repositorio": "https://github.com/raulfranco2345/portafolio",
            "aprendizaje": "Escribe aquí qué aprendiste en este proyecto.",
        },
        "texto": "Página de una sola vista con presentación, stack tecnológico, proyectos, eventos y "
                 "certificaciones, con navegación inferior pensada para celular. Después la conecté a una "
                 "API en FastAPI con un panel CMS para agregar y eliminar contenido sin tocar el HTML; los "
                 "datos se guardan en un archivo JSON y la página se actualiza sola cada pocos segundos.",
    },
    {
        "titulo": "GastoU",
        "resumen": "App móvil para que los estudiantes controlen sus gastos, presupuesto y metas de ahorro.",
        "etiquetas": ["proyecto", "móvil", "equipo"],
        "extra": {
            "tecnologias": "Kotlin, Jetpack Compose, Material 3, MVVM",
            "repositorio": "https://github.com/raulfranco2345/Gasto_U",
            "aprendizaje": "Escribe aquí qué aprendiste en este proyecto.",
        },
        "texto": "Aplicación Android desarrollada en equipo para la materia de Desarrollo de Aplicaciones "
                 "Móviles. Permite registrarse e iniciar sesión, agregar gastos con categoría, fecha y método "
                 "de pago, definir un presupuesto mensual, crear metas de ahorro, consultar el historial y "
                 "exportar reportes en PDF. Está organizada con arquitectura MVVM y pantallas en Jetpack Compose.",
    },
    {
        "titulo": "Análisis Estadístico e IA",
        "resumen": "App interactiva para analizar distribuciones y resolver pruebas de hipótesis Z.",
        "etiquetas": ["proyecto", "estadística", "datos"],
        "extra": {
            "tecnologias": "Python, Streamlit, Pandas, NumPy, SciPy, Matplotlib, Seaborn",
            "repositorio": "https://github.com/raulfranco2345/estadistica-proyecto",
            "aprendizaje": "Escribe aquí qué aprendiste en este proyecto.",
        },
        "texto": "Proyecto final de Estadística. La app genera datos o carga un CSV, muestra histograma y "
                 "diagrama de caja, y diagnostica si la variable es normal, su sesgo y sus valores atípicos. "
                 "Después resuelve una prueba Z bilateral o de una cola, dibuja la curva con la región crítica "
                 "y le pide al usuario que tome su propia decisión para validarla. Incluye un módulo preparado "
                 "para conectar un asistente de IA con Gemini.",
    },
    {
        "titulo": "Sistema de Pizzería",
        "resumen": "Sistema web completo para una pizzería: pedidos en línea, mostrador, cocina y administración.",
        "etiquetas": ["proyecto", "web", "equipo"],
        "extra": {
            "tecnologias": "React, Vite, Tailwind CSS, Node.js, Express, MongoDB",
            "repositorio": "https://github.com/9edroPablo/pizzeria-system",
            "aprendizaje": "Escribe aquí qué aprendiste en este proyecto.",
        },
        "texto": "Proyecto final en equipo. Los clientes consultan el menú, arman su carrito, hacen su pedido "
                 "y siguen su estado en tiempo real. El personal usa pantallas operativas de mostrador y cocina, "
                 "y el administrador controla si la tienda está abierta y consulta el historial y los tiempos de "
                 "espera. Mi parte fue el frontend operativo: la lógica del carrito, las peticiones HTTP y las "
                 "pantallas de Mostrador y Cocina.",
    },
    {
        "titulo": "Catálogo de personajes con MVVM",
        "resumen": "Práctica de Android para aplicar la arquitectura MVVM con Jetpack Compose.",
        "etiquetas": ["proyecto", "móvil", "práctica"],
        "extra": {
            "tecnologias": "Kotlin, Jetpack Compose, MVVM, Navigation",
            "repositorio": "https://github.com/raulfranco2345/mvvm_c",
            "aprendizaje": "Escribe aquí qué aprendiste en este proyecto.",
        },
        "texto": "App de práctica que muestra una lista de personajes en tarjetas y una pantalla de detalle. "
                 "Separa el modelo de datos, el ViewModel con su estado de interfaz (UiState) y las pantallas "
                 "en Compose, con navegación entre la lista y el detalle.",
    },
]

EVENTOS = [
    {
        "titulo": "ExpoCiencias Chiapas 2026",
        "resumen": "La UP Chiapas obtuvo pases a la etapa nacional y varios primeros lugares.",
        "extra": {"fechaEvento": "2026-06-24", "lugar": "Chiapas", "categoria": "Concurso"},
        "texto": "La universidad consiguió dos acreditaciones para la etapa nacional de ExpoCiencias 2026 "
                 "en Nuevo León, además de tres primeros lugares y un segundo lugar en la etapa estatal.",
    },
    {
        "titulo": "Feria Agroindustrial 2026",
        "resumen": "Estudiantes de Ingeniería Agroindustrial presentaron 25 proyectos.",
        "extra": {"fechaEvento": "2026-07-29", "lugar": "UP Chiapas, Suchiapa", "categoria": "Feria de proyectos"},
        "texto": "Feria organizada en el campus para mostrar proyectos de innovación y emprendimiento de "
                 "Ingeniería Agroindustrial, enfocados en el aprovechamiento de materias primas de la región.",
    },
    {
        "titulo": "Segunda Feria por la Paz, la Salud y el Bienestar",
        "resumen": "Jornada con módulos de salud física y mental para la comunidad universitaria.",
        "extra": {"fechaEvento": "2026-10-07", "lugar": "UP Chiapas, Suchiapa", "categoria": "Feria"},
        "texto": "Varias instituciones instalaron módulos en el campus para orientar a los estudiantes "
                 "sobre salud física y mental, prevención de adicciones y convivencia sana.",
    },
    {
        "titulo": "La UP Chiapas en la Feria Chiapas 2025",
        "resumen": "Stand con proyectos tecnológicos de estudiantes y la oferta académica.",
        "extra": {"fechaEvento": "2025-12-01", "lugar": "Feria Chiapas, Tuxtla Gutiérrez", "categoria": "Exposición"},
        "texto": "La universidad instaló un stand en la Feria Chiapas para mostrar al público proyectos "
                 "académicos y tecnológicos de sus estudiantes, junto con su oferta de carreras.",
    },
    {
        "titulo": "Presentación de 26 proyectos de innovación",
        "resumen": "La universidad presentó 26 proyectos de estudiantes enfocados en innovación y desarrollo.",
        "extra": {"fechaEvento": "2026-04-24", "lugar": "UP Chiapas", "categoria": "Exposición de proyectos"},
        "texto": "Jornada en la que estudiantes de la UP Chiapas mostraron 26 proyectos pensados para la "
                 "innovación y el desarrollo de la región.",
    },
    {
        "titulo": "Primer Congreso Internacional de Administración y Negocios",
        "resumen": "Congreso de dos días con un Pabellón Empresarial, organizado por la Licenciatura en Administración.",
        "extra": {"fechaEvento": "2025-11-06", "lugar": "UP Chiapas", "categoria": "Congreso"},
        "texto": "Primera edición del congreso internacional de la universidad, del 6 al 7 de noviembre de 2025. "
                 "Como parte del congreso se montó el Pabellón Empresarial 2025.",
    },
]


COMPLETA = "(Completa aquí con lo que tú viviste y luego borra esta línea.)"

ANECDOTAS = [
    {
        "titulo": "El día que regalaron boletos para ver a Shakira",
        "resumen": "Shakira vino a Tuxtla y, días antes del concierto, empezaron a regalar boletos a universitarios.",
        "fecha": "2026-02-21",
        "etiquetas": ["anécdota", "Tuxtla", "concierto"],
        "bloques": [
            ("parrafo", "El 21 de febrero de 2026 Shakira se presentó en el Estadio Víctor Manuel Reyna de Tuxtla "
                        "Gutiérrez con su gira Las Mujeres Ya No Lloran. Los boletos costaban miles de pesos, así que "
                        "para muchos estudiantes parecía imposible ir."),
            ("parrafo", "Pocos días antes del concierto pasó algo que nadie esperaba: empezaron a regalar boletos en "
                        "módulos instalados en el estado y se convocó a estudiantes universitarios para recogerlos. "
                        "La noticia corrió rapidísimo por los grupos de la escuela."),
            ("parrafo", COMPLETA + " Por ejemplo: cómo te enteraste, si fuiste con tus compañeros, cómo fue la fila y qué se sintió estar ahí."),
        ],
    },
    {
        "titulo": "Batallas de aura en la Politécnica",
        "resumen": "La moda de ganar y perder puntos de aura llegó a los pasillos de la universidad.",
        "fecha": "",
        "etiquetas": ["anécdota", "UP Chiapas", "compañeros"],
        "bloques": [
            ("parrafo", "En internet se puso de moda medir el \"aura\" de las personas: hacer algo con estilo te "
                        "suma puntos y hacer el ridículo te los quita. Como toda tendencia, terminó llegando a los "
                        "salones y pasillos de la Politécnica."),
            ("parrafo", COMPLETA + " Por ejemplo: cómo eran las batallas, quién ganaba más aura, la jugada más legendaria y la que más aura hizo perder."),
        ],
    },
    {
        "titulo": "Cuando Suchiapa se quedó sin luz",
        "resumen": "Vivir en Suchiapa también es aprender a estudiar y programar sin energía eléctrica.",
        "fecha": "2026-09-30",
        "etiquetas": ["anécdota", "Suchiapa", "vida diaria"],
        "bloques": [
            ("parrafo", "A finales de septiembre de 2026 hubo un apagón general en Suchiapa que se prolongó durante "
                        "la noche, sin que la CFE diera una explicación. No era la primera vez: en temporada de calor "
                        "varios municipios de la zona, Suchiapa entre ellos, han pasado días con cortes de luz."),
            ("parrafo", "Para un estudiante de software, quedarse sin luz significa laptop con poca batería, sin "
                        "internet y con entregas pendientes."),
            ("parrafo", COMPLETA + " Por ejemplo: qué estabas haciendo cuando se fue la luz, cómo entregaste tus tareas y qué aprendiste a hacer para que no te vuelva a pasar."),
        ],
    },
    {
        "titulo": "El día que la presidenta vino a la Politécnica",
        "resumen": "Claudia Sheinbaum visitó la UP Chiapas para entregar la beca Gertrudis Bocanegra.",
        "fecha": "2026-11-07",
        "etiquetas": ["anécdota", "UP Chiapas", "becas"],
        "bloques": [
            ("parrafo", "El sábado 7 de noviembre de 2026 la presidenta Claudia Sheinbaum llegó a la Universidad "
                        "Politécnica de Chiapas, en Suchiapa, para un evento de Becas para el Bienestar. Ahí se "
                        "entregaron tarjetas de la beca Gertrudis Bocanegra a estudiantes de educación superior."),
            ("parrafo", "Durante el evento se mencionó que la universidad tiene más de tres mil estudiantes en diez "
                        "ingenierías. Ese día el campus estuvo lleno como pocas veces."),
            ("parrafo", COMPLETA + " Por ejemplo: cómo se preparó la escuela, dónde estabas, si recibiste la beca y qué significa para ti."),
        ],
    },
]


def main():
    blogs = peticion("GET", "/blogs")
    blog = next((b for b in blogs if b["slug"] == BLOG_SLUG), None)
    if blog is None:
        print(f"No encontré el blog con slug '{BLOG_SLUG}'.")
        return

    existentes = peticion("GET", f"/blogs/{blog['id']}/articulos")

    # 1. Borrar entradas de ejemplo
    for a in existentes:
        if a["titulo"] in EJEMPLOS_A_BORRAR:
            peticion("DELETE", f"/articulos/{a['id']}")
            print(f"Eliminado ejemplo: {a['titulo']}")

    titulos = {a["titulo"] for a in existentes}
    n = 0

    # 2. Crear proyectos y eventos
    for tipo, lista in (("proyecto", PROYECTOS), ("evento", EVENTOS)):
        for item in lista:
            if item["titulo"] in titulos:
                print(f"Ya existía, se omite: {item['titulo']}")
                continue
            n += 1
            articulo = {
                "blogId": blog["id"],
                "tipo": tipo,
                "titulo": item["titulo"],
                "resumen": item["resumen"],
                "portada": "",
                "estado": "publicado",
                "fecha": item["extra"].get("fechaEvento", ""),
                "etiquetas": item.get("etiquetas", ["evento", "UP Chiapas"]),
                "extra": item["extra"],
                "bloques": [parrafo(n, item["texto"])],
            }
            peticion("POST", "/articulos", articulo)
            print(f"Creado ({tipo}): {item['titulo']}")

    # 3. Crear anécdotas (como borrador)
    for item in ANECDOTAS:
        if item["titulo"] in titulos:
            print(f"Ya existía, se omite: {item['titulo']}")
            continue
        n += 1
        bloques = [
            {"id": f"auto_{n}_{i}", "tipo": tipo, "texto": texto, "url": ""}
            for i, (tipo, texto) in enumerate(item["bloques"])
        ]
        articulo = {
            "blogId": blog["id"],
            "tipo": "anecdota",
            "titulo": item["titulo"],
            "resumen": item["resumen"],
            "portada": "",
            "estado": "borrador",
            "fecha": item["fecha"],
            "etiquetas": item["etiquetas"],
            "extra": {},
            "bloques": bloques,
        }
        peticion("POST", "/articulos", articulo)
        print(f"Creado (anécdota, borrador): {item['titulo']}")

    print("Listo. Abre la Vista pública para revisarlo.")


if __name__ == "__main__":
    try:
        main()
    except OSError:
        print("No se pudo conectar con la API. ¿Está encendido el backend en el puerto 8001?")
