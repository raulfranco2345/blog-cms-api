"""Crea dos blogs de demostración para mostrar que el CMS administra varios blogs.

Uso (con el backend encendido en el puerto 8001):
    python cargar_blogs_demo.py

- Si un blog con el mismo slug ya existe, no lo vuelve a crear.
- Los autores son perfiles de demostración (no son personas reales).
"""
import json
import urllib.request
from datetime import date, timedelta

API = "http://localhost:8001/api"


def peticion(metodo, ruta, datos=None):
    cuerpo = json.dumps(datos).encode("utf-8") if datos is not None else None
    req = urllib.request.Request(
        f"{API}{ruta}", data=cuerpo, method=metodo,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as res:
        return json.loads(res.read().decode("utf-8"))


def hace(dias):
    return (date.today() - timedelta(days=dias)).isoformat()


# Cada artículo: (tipo, título, resumen, extra, [párrafos], etiquetas, días atrás)
BLOGS = [
    {
        "blog": {
            "nombre": "Bitácora Mecatrónica",
            "slug": "bitacora-mecatronica",
            "descripcion": "Robots, sensores y mucho cautín: lo que voy construyendo en Ingeniería Mecatrónica en la UP Chiapas.",
            "autor": "Estudiante de Mecatrónica (demo)",
            "color": "#1F5F8B",
        },
        "articulos": [
            ("presentacion", "Bienvenidos al taller",
             "Un espacio para documentar prototipos, errores y aprendizajes de mecatrónica.", {},
             ["Este blog nació para no olvidar cómo resolví cada problema: desde el primer LED que encendí con "
              "Arduino hasta los robots que hoy armamos en equipo.",
              "Aquí vas a encontrar proyectos, eventos de robótica y una que otra historia del laboratorio."],
             ["presentación"], 200),
            ("proyecto", "Brazo robótico de cuatro ejes",
             "Brazo impreso en 3D controlado con servomotores y una app de celular.",
             {"tecnologias": "Arduino, C++, Impresión 3D, Bluetooth", "repositorio": "",
              "aprendizaje": "A calibrar servomotores y a planear trayectorias sin que el brazo choque consigo mismo."},
             ["Diseñé las piezas en Fusion 360 y las imprimí en PLA. Cada eje usa un servomotor y el control se "
              "hace desde una app sencilla que envía comandos por Bluetooth.",
              "La parte más difícil fue compensar el peso del brazo extendido: tuve que cambiar dos servos por "
              "unos de mayor torque."],
             ["robótica", "arduino"], 150),
            ("proyecto", "Seguidor de línea para competencia",
             "Robot velocista con control PID y sensores infrarrojos.",
             {"tecnologias": "Arduino Nano, Control PID, Sensores IR", "repositorio": "",
              "aprendizaje": "Que un buen ajuste del PID vale más que un motor más rápido."},
             ["Usamos un arreglo de ocho sensores infrarrojos y un controlador PID para mantener el robot sobre la línea.",
              "Después de muchas pruebas en la pista del laboratorio logramos bajar el tiempo de vuelta casi a la mitad."],
             ["robótica", "control"], 95),
            ("proyecto", "Invernadero automatizado",
             "Sistema que mide humedad y temperatura y riega solo cuando hace falta.",
             {"tecnologias": "ESP32, Sensores DHT22, Relevadores, MQTT", "repositorio": "",
              "aprendizaje": "A conectar sensores a internet y a cuidar el consumo de agua con datos reales."},
             ["Un ESP32 lee la humedad del suelo y la temperatura cada cinco minutos y activa una bomba de agua "
              "cuando el suelo está seco.",
              "Los datos se envían por MQTT a un panel donde se puede ver el historial del cultivo."],
             ["IoT", "automatización"], 40),
            ("evento", "Torneo estatal de robótica",
             "Competimos en la categoría de seguidor de línea.",
             {"fechaEvento": hace(120), "lugar": "Tuxtla Gutiérrez, Chiapas", "categoria": "Competencia"},
             ["Llevamos el seguidor de línea a su primera competencia. No ganamos, pero quedamos entre los diez "
              "mejores tiempos y nos llevamos muchas ideas para la siguiente versión."],
             ["robótica", "competencia"], 118),
            ("evento", "Taller de impresión 3D",
             "Taller abierto para aprender a diseñar y preparar piezas para imprimir.",
             {"fechaEvento": hace(60), "lugar": "UP Chiapas, Suchiapa", "categoria": "Taller"},
             ["Ayudé a impartir un taller para compañeros de primer cuatrimestre. Diseñamos un llavero y "
              "aprendimos a configurar la impresora para que la pieza no se despegara de la cama."],
             ["taller", "impresión 3D"], 58),
            ("anecdota", "El robot que salió volando",
             "Una prueba de velocidad que terminó con el robot fuera de la mesa.",
             {}, ["Subimos la velocidad al máximo para impresionar al profe y en la primera curva el robot salió "
                  "disparado de la mesa. Desde ese día todas las pruebas se hacen en el piso."],
             ["laboratorio", "anécdota"], 100),
            ("anecdota", "Soldando con la luz del celular",
             "Cuando se fue la luz en pleno armado del proyecto final.",
             {}, ["A dos días de la entrega se fue la luz en el laboratorio. Terminamos de soldar las últimas "
                  "conexiones con la linterna del celular y, sorprendentemente, todo funcionó a la primera."],
             ["laboratorio", "anécdota"], 30),
            ("cuatrimestre", "Primer cuatrimestre", "Electricidad, matemáticas y el primer circuito.",
             {"numero": "1", "cambios": "Empecé a ver los aparatos de mi casa como sistemas que puedo entender y reparar."},
             ["Cálculo, física y los primeros circuitos en protoboard. Mucho trabajo de base que después tuvo sentido."],
             ["primer cuatrimestre"], 210),
            ("cuatrimestre", "Segundo cuatrimestre", "Programación de microcontroladores.",
             {"numero": "2", "cambios": "Perdí el miedo a programar y aprendí a dividir un problema en partes pequeñas."},
             ["Conocí Arduino y la programación en C. El primer proyecto fue un semáforo y el último un pequeño robot."],
             ["segundo cuatrimestre"], 180),
            ("cuatrimestre", "Tercer cuatrimestre", "Control, sensores y trabajo en equipo.",
             {"numero": "3", "cambios": "Aprendí a trabajar con otras personas y a documentar lo que hago."},
             ["Teoría de control, sensores y el primer proyecto integrador en equipo: el seguidor de línea."],
             ["tercer cuatrimestre"], 90),
        ],
    },
    {
        "blog": {
            "nombre": "Sabores del Grijalva",
            "slug": "sabores-del-grijalva",
            "descripcion": "Ingeniería Agroindustrial desde Chiapas: transformar frutos de la región en productos con valor.",
            "autor": "Estudiante de Agroindustrial (demo)",
            "color": "#8A4B12",
        },
        "articulos": [
            ("presentacion", "Del campo al laboratorio",
             "Por qué decidí estudiar Ingeniería Agroindustrial en la UP Chiapas.", {},
             ["Crecí rodeado de huertos de mango y cacao. En la carrera aprendí que esos frutos pueden convertirse "
              "en productos que generen empleo en la región.",
              "En este blog comparto los proyectos y prácticas que hago en la universidad."],
             ["presentación"], 190),
            ("proyecto", "Mermelada de jocote sin azúcar añadida",
             "Producto endulzado solo con la fruta, con vida de anaquel de seis meses.",
             {"tecnologias": "Análisis fisicoquímico, Pasteurización, Control de calidad", "repositorio": "",
              "aprendizaje": "A medir grados Brix y pH para asegurar que el producto sea estable y seguro."},
             ["Formulamos una mermelada usando la pectina natural del jocote. Medimos grados Brix y pH en cada lote "
              "para mantener la calidad.",
              "La prueba sensorial con compañeros fue la parte más divertida del proyecto."],
             ["alimentos", "fruta regional"], 140),
            ("proyecto", "Harina de plátano verde",
             "Alternativa sin gluten aprovechando plátano que no llega al mercado.",
             {"tecnologias": "Deshidratación, Molienda, Análisis proximal", "repositorio": "",
              "aprendizaje": "Que el aprovechamiento de mermas puede ser un buen negocio."},
             ["Deshidratamos plátano verde a baja temperatura y lo molimos para obtener una harina con alto "
              "contenido de almidón resistente.",
              "Con ella preparamos galletas para una prueba de aceptación."],
             ["alimentos", "aprovechamiento"], 70),
            ("evento", "Feria Agroindustrial de la UP Chiapas",
             "Presentamos nuestros productos ante docentes y visitantes.",
             {"fechaEvento": hace(110), "lugar": "UP Chiapas, Suchiapa", "categoria": "Feria de proyectos"},
             ["Montamos un stand con la mermelada de jocote y la harina de plátano. Lo mejor fue escuchar las "
              "opiniones de quienes probaron los productos."],
             ["feria", "emprendimiento"], 108),
            ("evento", "Visita a una planta de café",
             "Recorrido por el proceso de beneficio húmedo y seco del café.",
             {"fechaEvento": hace(45), "lugar": "Región Sierra, Chiapas", "categoria": "Visita técnica"},
             ["Conocimos el proceso completo: despulpado, fermentación, secado y tostado. Ver la escala industrial "
              "cambió la forma en que imagino mis propios proyectos."],
             ["café", "visita técnica"], 44),
            ("anecdota", "El lote que se nos hizo caramelo",
             "Una práctica de laboratorio que salió dulce, pero no como esperábamos.",
             {}, ["Dejamos la mermelada cinco minutos de más en el fuego y terminamos con un caramelo de jocote. "
                  "No pasó el control de calidad, pero se acabó en el salón en diez minutos."],
             ["laboratorio", "anécdota"], 80),
            ("cuatrimestre", "Primer cuatrimestre", "Química, biología y mucho laboratorio.",
             {"numero": "1", "cambios": "Aprendí a ser ordenado y a anotar todo en la bitácora."},
             ["Química general, biología y las primeras prácticas de laboratorio con bata y lentes de seguridad."],
             ["primer cuatrimestre"], 200),
            ("cuatrimestre", "Segundo cuatrimestre", "Procesos y conservación de alimentos.",
             {"numero": "2", "cambios": "Empecé a ver cada fruta de la región como una oportunidad de producto."},
             ["Conocí los métodos de conservación: deshidratado, pasteurización y fermentación. "
              "Aquí nació la idea de la mermelada de jocote."],
             ["segundo cuatrimestre"], 130),
        ],
    },
]


def main():
    existentes = {b["slug"] for b in peticion("GET", "/blogs")}
    for datos in BLOGS:
        info = datos["blog"]
        if info["slug"] in existentes:
            print(f"Ya existía, se omite: {info['nombre']}")
            continue
        blog = peticion("POST", "/blogs", info)
        for i, (tipo, titulo, resumen, extra, parrafos, etiquetas, dias) in enumerate(datos["articulos"]):
            peticion("POST", "/articulos", {
                "blogId": blog["id"], "tipo": tipo, "titulo": titulo, "resumen": resumen,
                "portada": "", "estado": "publicado", "fecha": hace(dias),
                "etiquetas": etiquetas, "extra": extra,
                "bloques": [{"id": f"demo{blog['id']}_{i}_{j}", "tipo": "parrafo", "texto": t, "url": ""}
                            for j, t in enumerate(parrafos)],
            })
        print(f"Creado: {info['nombre']} con {len(datos['articulos'])} artículos")

    print("Listo. Para que también tengan visitas en Métricas:")
    print("  python simular_visitas.py --borrar")
    print("  python simular_visitas.py")


if __name__ == "__main__":
    try:
        main()
    except OSError:
        print("No se pudo conectar con la API. ¿Está encendido el backend en el puerto 8001?")
