# Barbería La Esquina

Landing page de una barbería ficticia, hecha con Flask, HTML, CSS y JavaScript. No usa base de datos.

## Ejecutar en local

```bash
python3 -m venv venv
source venv/bin/activate      # En Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Abrir http://localhost:8000

## Cambiar los datos

El nombre, el número de WhatsApp, los servicios, los precios y los testimonios están en `app.py`.
El horario que valida el formulario está al inicio de `static/js/script.js`.
Las imágenes están en `static/img/`.

## Publicar en Railway

1. Subir este proyecto a un repositorio de GitHub.
2. En Railway elegir "New Project" y luego "Deploy from GitHub repo".
3. Railway detecta el `Dockerfile` y asigna la variable `PORT`.
4. En "Settings" y "Networking", generar el dominio público.

## Créditos de las fotos

Imágenes de [Unsplash](https://unsplash.com), de Barney Goodman, Nate Johnston, Hai Phung, Nathon Oski,
MR. SHAVE, Joshua Lawrence, Ionela Mat, Jason Leung, Andrea Donato y Agustin Fernandez.
