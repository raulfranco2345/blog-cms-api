"""Publica todas las anécdotas del blog "desde-suchiapa" y muestra su estado.

Uso (con el backend encendido en el puerto 8001):
    python publicar_anecdotas.py
"""
import json
import urllib.request

API = "http://localhost:8001/api"
BLOG_SLUG = "desde-suchiapa"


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

    anecdotas = [a for a in peticion("GET", f"/blogs/{blog['id']}/articulos") if a["tipo"] == "anecdota"]
    if not anecdotas:
        print("No hay anécdotas en el blog. Ejecuta primero: python cargar_datos.py")
        return

    for a in anecdotas:
        antes = a["estado"]
        if antes != "publicado":
            a["estado"] = "publicado"
            peticion("PUT", f"/articulos/{a['id']}", a)
        print(f"{a['titulo']}: {antes} -> publicado")

    print("Listo. Recarga la Vista pública con Ctrl + Shift + R.")


if __name__ == "__main__":
    try:
        main()
    except OSError:
        print("No se pudo conectar con la API. ¿Está encendido el backend en el puerto 8001?")
