(function () {
  const zonaJuego = document.getElementById("zona-juego");
  if (!zonaJuego) return;

  const actividadId = Number(zonaJuego.dataset.actividadId);
  const estadoProgreso = document.getElementById("estado-progreso");
  const enunciadoEl = document.getElementById("enunciado-pregunta");
  const opcionesEl = document.getElementById("opciones-pregunta");
  const retroEl = document.getElementById("retroalimentacion");
  const botonSiguiente = document.getElementById("boton-siguiente");
  const zonaResumen = document.getElementById("zona-resumen");
  const textoResultado = document.getElementById("texto-resultado");
  const estadoMecanicaFinal = document.getElementById("estado-mecanica-final");

  let preguntas = [];
  let indice = 0;
  let aciertos = 0;
  const inicioMs = Date.now();

  function mostrarPregunta() {
    const pregunta = preguntas[indice];
    estadoProgreso.textContent = `Pregunta ${indice + 1} de ${preguntas.length}`;
    enunciadoEl.textContent = pregunta.enunciado;
    opcionesEl.innerHTML = "";
    retroEl.hidden = true;
    retroEl.className = "retroalimentacion";
    botonSiguiente.hidden = true;

    pregunta.opciones.forEach((opcion) => {
      const boton = document.createElement("button");
      boton.type = "button";
      boton.className = "boton opcion-juego";
      boton.textContent = opcion;
      boton.addEventListener("click", () => enviarRespuesta(pregunta.id, opcion, boton));
      opcionesEl.appendChild(boton);
    });
  }

  async function enviarRespuesta(preguntaId, respuesta, botonElegido) {
    const botones = opcionesEl.querySelectorAll("button");
    botones.forEach((b) => {
      b.disabled = true;
    });

    const resp = await fetch(`/api/actividades/${actividadId}/respuestas`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ pregunta_id: preguntaId, respuesta }),
    });
    const datos = await resp.json();

    retroEl.hidden = false;
    if (datos.correcta) {
      aciertos += 1;
      botonElegido.classList.add("opcion-correcta");
      retroEl.classList.add("aviso-exito");
      retroEl.textContent = "¡Muy bien!";
    } else {
      botonElegido.classList.add("opcion-incorrecta");
      retroEl.classList.add("aviso-error");
      retroEl.textContent = `La respuesta correcta era: ${datos.respuesta_correcta}`;
    }

    botonSiguiente.textContent =
      indice + 1 < preguntas.length ? "Siguiente pregunta" : "Terminar actividad";
    botonSiguiente.hidden = false;
  }

  async function finalizarActividad() {
    const duracionSegundos = Math.max(1, Math.round((Date.now() - inicioMs) / 1000));
    const resp = await fetch("/api/intentos", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        actividad_id: actividadId,
        aciertos,
        total: preguntas.length,
        duracion_segundos: duracionSegundos,
      }),
    });
    const intento = await resp.json();
    const progResp = await fetch("/api/progreso");
    const progreso = progResp.ok ? await progResp.json() : null;

    zonaJuego.hidden = true;
    zonaResumen.hidden = false;
    textoResultado.textContent = `Lograste ${intento.aciertos} de ${intento.total} aciertos (${intento.porcentaje}%).`;
    if (progreso && estadoMecanicaFinal) {
      estadoMecanicaFinal.innerHTML = `<p class="aviso-exito">Racha actual: <strong>${progreso.racha_actual}</strong> día(s) · Racha más larga: <strong>${progreso.racha_mas_larga}</strong> día(s) · Puntos: <strong>${progreso.puntos}</strong></p>`;
    }
  }

  botonSiguiente.addEventListener("click", () => {
    indice += 1;
    if (indice < preguntas.length) {
      mostrarPregunta();
    } else {
      finalizarActividad();
    }
  });

  fetch(`/api/actividades/${actividadId}/jugar`)
    .then((r) => {
      if (r.status === 401) {
        window.location.href = "/entrar";
        return null;
      }
      return r.json();
    })
    .then((datos) => {
      if (!datos) return;
      preguntas = datos.preguntas || [];
      if (preguntas.length === 0) {
        estadoProgreso.textContent = "Esta actividad no tiene preguntas todavía.";
        return;
      }
      mostrarPregunta();
    });
})();
