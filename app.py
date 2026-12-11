import os
from urllib.parse import quote

from flask import Flask, Response, redirect, render_template, request, url_for
from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

NEGOCIO = {
    "nombre": "Barbería La Esquina",
    "eslogan": "Tu corte, a tu hora",
    "whatsapp": "573238790751",
    "telefono_visible": "323 879 0751",
    "direccion": "Calle 72 # 41-23, Barranquilla",
    "instagram": "https://www.instagram.com/",
    "facebook": "https://www.facebook.com/",
}

SERVICIOS = [
    {
        "nombre": "Corte clásico",
        "descripcion": "Tijera y máquina con acabado limpio, para el día a día o la oficina.",
        "precio": "$18.000",
        "imagen": "servicio-01.webp",
        "alt": "Barbero cortando el cabello con tijeras y peine",
    },
    {
        "nombre": "Degradado",
        "descripcion": "Bajo, medio o alto, con contornos marcados y difuminado parejo.",
        "precio": "$22.000",
        "imagen": "servicio-02.webp",
        "alt": "Corte con máquina en la parte de atrás de la cabeza",
    },
    {
        "nombre": "Arreglo de barba",
        "descripcion": "Perfilado con navaja, toalla caliente y aceite para suavizar.",
        "precio": "$15.000",
        "imagen": "servicio-03.webp",
        "alt": "Cliente recostado mientras le arreglan la barba",
    },
    {
        "nombre": "Corte y barba",
        "descripcion": "El servicio completo para salir listo en una sola visita.",
        "precio": "$30.000",
        "imagen": "servicio-04.webp",
        "alt": "Hombre con barba mientras le cortan el cabello",
    },
    {
        "nombre": "Corte para niños",
        "descripcion": "Con paciencia y buen trato para los menores de 12 años.",
        "precio": "$15.000",
        "imagen": "servicio-05.webp",
        "alt": "Silla de barbería lista para atender a los niños",
    },
    {
        "nombre": "Color",
        "descripcion": "Tinturado o cubrimiento de canas con productos de buena calidad.",
        "precio": "Desde $45.000",
        "imagen": "servicio-06.webp",
        "alt": "Estilista preparando tinte con una brocha",
    },
]

BENEFICIOS = [
    {
        "titulo": "Sin filas",
        "texto": "Separas tu hora por WhatsApp y te atendemos puntual.",
    },
    {
        "titulo": "Higiene primero",
        "texto": "Herramientas desinfectadas y cuchilla nueva para cada cliente.",
    },
    {
        "titulo": "Barberos con experiencia",
        "texto": "Te asesoramos para elegir el corte que mejor te queda.",
    },
]

GALERIA = [
    {"imagen": "galeria-01.webp", "alt": "Tres sillas de barbería frente a una pared de ladrillo"},
    {"imagen": "galeria-02.webp", "alt": "Pasillo de la barbería con sillas y lámparas"},
    {"imagen": "galeria-03.webp", "alt": "Tijeras, máquinas y peine sobre una mesa"},
    {"imagen": "galeria-04.webp", "alt": "Barbero perfilando un corte con navaja"},
]

TESTIMONIOS = [
    {
        "nombre": "Carlos M.",
        "texto": "Llegué a la hora que pedí y no tuve que esperar. El degradado quedó muy bien.",
    },
    {
        "nombre": "Andrés R.",
        "texto": "Llevo a mi hijo y siempre lo atienden con paciencia.",
    },
    {
        "nombre": "Julián P.",
        "texto": "El arreglo de barba con toalla caliente vale cada peso.",
    },
]

CAMPOS_RESERVA = {
    "nombre": "Nombre",
    "telefono": "Celular",
    "servicio": "Servicio",
    "fecha": "Fecha",
    "hora": "Hora",
}


def datos_estructurados():
    return {
        "@context": "https://schema.org",
        "@type": "BarberShop",
        "name": NEGOCIO["nombre"],
        "slogan": NEGOCIO["eslogan"],
        "telephone": "+" + NEGOCIO["whatsapp"],
        "url": url_for("inicio", _external=True),
        "image": url_for("static", filename="img/hero.webp", _external=True),
        "address": {
            "@type": "PostalAddress",
            "streetAddress": NEGOCIO["direccion"].split(",")[0],
            "addressLocality": "Barranquilla",
            "addressCountry": "CO",
        },
        "openingHours": ["Mo-Sa 09:00-20:00", "Su 09:00-14:00"],
        "priceRange": "$15.000 - $45.000",
    }


@app.route("/")
def inicio():
    return render_template(
        "index.html",
        negocio=NEGOCIO,
        servicios=SERVICIOS,
        beneficios=BENEFICIOS,
        galeria=GALERIA,
        testimonios=TESTIMONIOS,
        datos=datos_estructurados(),
    )


@app.route("/reserva", methods=["POST"])
def reserva():
    datos = {campo: request.form.get(campo, "").strip() for campo in CAMPOS_RESERVA}
    if not all(datos.values()):
        return redirect(url_for("inicio", _anchor="reserva"))

    lineas = ["Hola, quiero agendar una cita."]
    lineas += [f"{titulo}: {datos[campo]}" for campo, titulo in CAMPOS_RESERVA.items()]
    comentario = request.form.get("comentario", "").strip()
    if comentario:
        lineas.append(f"Comentario: {comentario}")

    mensaje = "\n".join(lineas)
    return redirect(f"https://wa.me/{NEGOCIO['whatsapp']}?text={quote(mensaje)}")


@app.route("/robots.txt")
def robots():
    texto = f"User-agent: *\nAllow: /\nSitemap: {url_for('sitemap', _external=True)}\n"
    return Response(texto, mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap():
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"<url><loc>{url_for('inicio', _external=True)}</loc></url>"
        "</urlset>"
    )
    return Response(xml, mimetype="application/xml")


if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 8000)))
