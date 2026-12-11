# Barbería La Esquina

Landing page de una barbería ficticia en Barranquilla, hecha con Flask, HTML, CSS y JavaScript. No usa base de datos.

**Página publicada:** https://landing-page-production-4970f875.up.railway.app/

Taller de Landing Page con IA · ADSO23

Integrantes: Keyner Farid Pérez Castro y Kenneth Benavidez

## Funcionalidades

- Menú de navegación, desplegable en celular
- Portada con llamado a la acción para agendar cita
- Seis servicios con imagen, descripción y precio
- Beneficios, promoción destacada, galería y testimonios ficticios
- Contacto con teléfono, horarios, ubicación y redes sociales
- Formulario validado que arma el mensaje de la cita y abre WhatsApp, también sin JavaScript
- Botón de WhatsApp que aparece al bajar por la página
- Diseño adaptable a celular, tablet y escritorio
- Accesibilidad básica y SEO: textos alternativos, navegación con teclado, metadatos, `robots.txt` y `sitemap.xml`

## Estructura

```
landing-page/
├── app.py
├── requirements.txt
├── Dockerfile
├── templates/
│   └── index.html
└── static/
    ├── css/styles.css
    ├── js/script.js
    └── img/
```

## Ejecutar en local

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

En Windows se activa con `venv\Scripts\activate`.

Abrir http://localhost:8000

## Cambiar los datos

El nombre, el número de WhatsApp, los servicios, los precios y los testimonios están en `app.py`.
El horario que valida el formulario está al inicio de `static/js/script.js`.
Las imágenes están en `static/img/`.

## Publicar en Railway

1. Subir el proyecto a un repositorio de GitHub.
2. En Railway elegir "New Project" y luego "Deploy from GitHub repo".
3. Railway usa el `Dockerfile` y asigna la variable `PORT`.
4. En "Settings" y "Networking", generar el dominio público.

Cada push a la rama `main` vuelve a publicar la página.

## Herramientas usadas

ChatGPT para definir el negocio, Gemini para el boceto, OpenCode con los modelos Big Pickle y Nemotron para revisar el código, y Claude como asistente de desarrollo. El detalle está en el documento de evidencias del taller.

## Créditos de las fotos

Imágenes de [Unsplash](https://unsplash.com), de Barney Goodman, Nate Johnston, Hai Phung, Nathon Oski,
MR. SHAVE, Joshua Lawrence, Ionela Mat, Jason Leung, Andrea Donato y Agustin Fernandez.
