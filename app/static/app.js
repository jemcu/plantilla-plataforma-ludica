// Registro del service worker e instalación de la PWA.

if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("/sw.js").catch((error) => {
      console.error("No se pudo registrar el service worker:", error);
    });
  });
}

const botonInstalar = document.getElementById("boton-instalar");
const ayudaInstalacion = document.getElementById("ayuda-instalacion");
let solicitudInstalacion = null;

const agenteUsuario = navigator.userAgent;
const esIos =
  /iphone|ipad|ipod/i.test(agenteUsuario) ||
  (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
const esAndroid = /android/i.test(agenteUsuario);

function mostrarAyudaInstalacion() {
  if (!ayudaInstalacion) return;

  if (esIos) {
    ayudaInstalacion.textContent =
      "En iPhone o iPad, abre esta página en Safari, toca Compartir y luego Agregar a pantalla de inicio.";
  } else if (esAndroid) {
    ayudaInstalacion.textContent =
      "En Android, abre el menú del navegador y elige Instalar aplicación o Añadir a pantalla de inicio.";
  } else {
    ayudaInstalacion.textContent =
      "Abre el menú del navegador y busca Instalar aplicación o Instalar este sitio como aplicación.";
  }

  ayudaInstalacion.hidden = false;
}

function marcarComoInstalada() {
  if (botonInstalar) botonInstalar.hidden = true;
  if (ayudaInstalacion) {
    ayudaInstalacion.textContent = "La aplicación ya está instalada en este dispositivo.";
    ayudaInstalacion.hidden = false;
  }
}

window.addEventListener("beforeinstallprompt", (evento) => {
  evento.preventDefault();
  solicitudInstalacion = evento;
  if (ayudaInstalacion) ayudaInstalacion.hidden = true;
});

window.addEventListener("appinstalled", marcarComoInstalada);

const yaInstalada =
  window.matchMedia("(display-mode: standalone)").matches || navigator.standalone;
if (yaInstalada) marcarComoInstalada();

if (botonInstalar) {
  botonInstalar.addEventListener("click", async () => {
    const solicitud = solicitudInstalacion;
    if (!solicitud) {
      mostrarAyudaInstalacion();
      return;
    }

    solicitudInstalacion = null;
    if (ayudaInstalacion) ayudaInstalacion.hidden = true;

    try {
      await solicitud.prompt();
      const { outcome } = await solicitud.userChoice;
      if (outcome === "dismissed") mostrarAyudaInstalacion();
    } catch (error) {
      console.error("No se pudo abrir el aviso de instalación:", error);
      mostrarAyudaInstalacion();
    }
  });
}
