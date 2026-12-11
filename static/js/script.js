const HORARIO = {
  semana: { abre: "09:00", cierra: "20:00" },
  domingo: { abre: "09:00", cierra: "14:00" },
};

document.documentElement.classList.add("js");

const botonMenu = document.querySelector(".boton-menu");
const menu = document.querySelector("#menu");
const formulario = document.querySelector("#reserva");
const aviso = formulario.querySelector(".aviso");
const { nombre, telefono, servicio, fecha, hora, comentario } = formulario.elements;

formulario.noValidate = true;

function abrirMenu(abierto) {
  menu.classList.toggle("abierto", abierto);
  botonMenu.setAttribute("aria-expanded", String(abierto));
}

botonMenu.addEventListener("click", () => {
  abrirMenu(!menu.classList.contains("abierto"));
});

menu.addEventListener("click", (evento) => {
  const enlace = evento.target.closest("a");
  if (!enlace) return;
  abrirMenu(false);
  document.querySelector(enlace.getAttribute("href"))?.focus({ preventScroll: true });
});

document.addEventListener("keydown", (evento) => {
  if (evento.key === "Escape" && menu.classList.contains("abierto")) {
    abrirMenu(false);
    botonMenu.focus();
  }
});

function fechaDeHoy() {
  const ahora = new Date();
  const mes = String(ahora.getMonth() + 1).padStart(2, "0");
  const dia = String(ahora.getDate()).padStart(2, "0");
  return `${ahora.getFullYear()}-${mes}-${dia}`;
}

function validarHora() {
  if (!hora.value) return "Elige una hora.";
  if (!fecha.value) return "";

  const esDomingo = new Date(`${fecha.value}T00:00`).getDay() === 0;
  const { abre, cierra } = esDomingo ? HORARIO.domingo : HORARIO.semana;

  if (hora.value < abre || hora.value >= cierra) {
    return `Ese día atendemos de ${abre} a ${cierra}.`;
  }
  if (new Date(`${fecha.value}T${hora.value}`) < new Date()) {
    return "Esa hora ya pasó.";
  }
  return "";
}

function limpiarTelefono() {
  return telefono.value.replace(/[\s-]/g, "").replace(/^\+?57(?=3\d{9}$)/, "");
}

const validaciones = {
  nombre: () =>
    /^[a-zA-ZÁÉÍÓÚÜÑáéíóúüñ' ]{3,}$/.test(nombre.value.trim()) ? "" : "Escribe tu nombre, solo con letras.",
  telefono: () =>
    /^3\d{9}$/.test(limpiarTelefono())
      ? ""
      : "Escribe un celular de 10 dígitos que empiece por 3.",
  servicio: () => (servicio.value ? "" : "Elige un servicio."),
  fecha: () => {
    if (!fecha.value) return "Elige una fecha.";
    return fecha.value < fechaDeHoy() ? "La fecha ya pasó." : "";
  },
  hora: validarHora,
};

function validarCampo(campo) {
  const mensaje = validaciones[campo]();
  document.querySelector(`#error-${campo}`).textContent = mensaje;
  formulario.elements[campo].setAttribute("aria-invalid", String(Boolean(mensaje)));
  return !mensaje;
}

function crearMensaje() {
  const [anio, mes, dia] = fecha.value.split("-");
  const lineas = [
    "Hola, quiero agendar una cita.",
    `Nombre: ${nombre.value.trim()}`,
    `Celular: ${limpiarTelefono()}`,
    `Servicio: ${servicio.value}`,
    `Fecha: ${dia}/${mes}/${anio}`,
    `Hora: ${hora.value}`,
  ];

  if (comentario.value.trim()) {
    lineas.push(`Comentario: ${comentario.value.trim()}`);
  }
  return lineas.join("\n");
}

formulario.addEventListener("submit", (evento) => {
  evento.preventDefault();
  aviso.textContent = "";

  const invalidos = Object.keys(validaciones).filter((campo) => !validarCampo(campo));
  if (invalidos.length) {
    const total = invalidos.length === 1 ? "1 campo" : `${invalidos.length} campos`;
    aviso.textContent = `Revisa ${total} del formulario.`;
    formulario.elements[invalidos[0]].focus();
    return;
  }

  const url = `https://wa.me/${formulario.dataset.whatsapp}?text=${encodeURIComponent(crearMensaje())}`;
  const ventana = window.open(url, "_blank");
  if (!ventana) {
    window.location.href = url;
    return;
  }
  ventana.opener = null;
  aviso.textContent = "Abrimos WhatsApp con tu mensaje. Solo falta que lo envíes.";
});

formulario.addEventListener("input", (evento) => {
  const campo = evento.target.name;
  if (evento.target.getAttribute("aria-invalid") === "true") validarCampo(campo);
  if (campo === "fecha" && hora.value) validarCampo("hora");
});

fecha.min = fechaDeHoy();

document.querySelectorAll("[data-servicio]").forEach((enlace) => {
  enlace.addEventListener("click", () => {
    servicio.value = enlace.dataset.servicio;
  });
});

if ("IntersectionObserver" in window) {
  const observador = new IntersectionObserver((entradas) => {
    entradas.forEach((entrada) => {
      if (!entrada.isIntersecting) return;
      entrada.target.classList.add("visible");
      observador.unobserve(entrada.target);
    });
  });

  document.documentElement.classList.add("animar");
  document.querySelectorAll(".aparece").forEach((elemento) => observador.observe(elemento));
}

const botonWhatsapp = document.querySelector(".flotante");
const portada = document.querySelector(".portada");

function mostrarWhatsapp() {
  botonWhatsapp.classList.toggle("mostrar", window.scrollY > portada.offsetHeight / 2);
}

window.addEventListener("scroll", mostrarWhatsapp, { passive: true });
mostrarWhatsapp();

document.querySelector("#anio").textContent = new Date().getFullYear();
