(() => {
  const app = document.getElementById("app");
  const API_URL = app.dataset.apiUrl.replace(/\/$/, "");
  const ANALYZE_URL = `${API_URL}/api/v1/fatigue/analyze`;
  const HISTORY_URL = `${API_URL}/api/v1/fatigue/history`;
  const HEALTH_URL = `${API_URL}/health`;

  const INTERVAL_MS = 1000;   // un fotograma por segundo
  const CLOSED_LIMIT = 2;     // fotogramas seguidos con ojos cerrados para alertar
  const FRAME_WIDTH = 480;    // ancho al que se reduce el fotograma antes de enviarlo

  const $ = (id) => document.getElementById(id);
  const video = $("video");
  const canvas = $("canvas");
  const btnStart = $("btn-start");
  const btnStop = $("btn-stop");
  const btnHistory = $("btn-history");

  let stream = null;
  let timer = null;
  let busy = false;          // evita enviar un fotograma si el anterior no ha respondido
  let closedStreak = 0;      // ojos cerrados consecutivos
  let wasFatigue = false;
  let audioCtx = null;
  let alarmTimer = null;

  /* ---------- Interfaz ---------- */

  function setStatus(text, kind) {
    const el = $("status");
    el.textContent = text;
    el.className = `badge text-bg-${kind}`;
  }

  function setValues(values) {
    $("eye-state").textContent = values.eye;
    $("ear-value").textContent = values.ear;
    $("mar-value").textContent = values.mar;
    $("yawn-value").textContent = values.yawn;
    $("confidence-value").textContent = values.conf;
  }

  function setRisk(level) {
    const colors = { LOW: "success", MEDIUM: "warning", HIGH: "danger" };
    const el = $("risk-badge");
    el.textContent = level || "—";
    el.className = `badge text-bg-${colors[level] || "secondary"}`;
  }

  function showAlert(on, message) {
    $("alert-banner").classList.toggle("d-none", !on);
    document.body.classList.toggle("alarm-active", on);
    if (on) {
      $("alert-message").textContent = message;
      startAlarm();
    } else {
      stopAlarm();
    }
  }

  /* ---------- Alarma sonora ---------- */

  function beep() {
    if (!audioCtx) return;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = "square";
    osc.frequency.value = 880;
    gain.gain.value = 0.15;
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    osc.start();
    osc.stop(audioCtx.currentTime + 0.35);
  }

  function startAlarm() {
    if (alarmTimer) return;
    beep();
    alarmTimer = setInterval(beep, 700);
  }

  function stopAlarm() {
    clearInterval(alarmTimer);
    alarmTimer = null;
  }

  /* ---------- Resultados del análisis ---------- */

  function render(data) {
    if (!data.face_detected) {
      closedStreak = 0;
      wasFatigue = false;
      setValues({ eye: "—", ear: "—", mar: "—", yawn: "—", conf: "—" });
      setRisk(null);
      setStatus("No se detecta el rostro", "warning");
      showAlert(false);
      return;
    }

    closedStreak = data.eye_state === "closed" ? closedStreak + 1 : 0;

    setValues({
      eye: data.eye_state === "closed" ? "Cerrados" : "Abiertos",
      ear: data.ear_ratio,
      mar: data.mar_ratio,
      yawn: data.yawning ? "Sí" : "No",
      conf: `${Math.round(data.confidence * 100)}%`,
    });
    setRisk(data.risk_level);

    const eyesFatigue = closedStreak >= CLOSED_LIMIT;
    const fatigue = eyesFatigue || data.yawning;

    if (fatigue) {
      showAlert(
        true,
        eyesFatigue
          ? "¡Ojos cerrados! Posible microsueño"
          : "Bostezo detectado: señales de fatiga"
      );
      setStatus("ALERTA DE FATIGA", "danger");
      if (!wasFatigue) loadHistory();   // actualiza el historial al empezar la alerta
    } else {
      showAlert(false);
      setStatus("Conductor atento", "success");
    }
    wasFatigue = fatigue;
  }

  /* ---------- Captura y envío ---------- */

  async function tick() {
    if (busy || !stream || video.readyState < 2) return;
    busy = true;
    try {
      const height = Math.round((FRAME_WIDTH * video.videoHeight) / video.videoWidth);
      canvas.width = FRAME_WIDTH;
      canvas.height = height;
      canvas.getContext("2d").drawImage(video, 0, 0, FRAME_WIDTH, height);

      const blob = await new Promise((resolve) => canvas.toBlob(resolve, "image/jpeg", 0.8));
      if (!blob) throw new Error("No se pudo capturar el fotograma");

      const form = new FormData();
      form.append("file", blob, "frame.jpg");

      const res = await fetch(ANALYZE_URL, { method: "POST", body: form });
      if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        throw new Error(err.detail || `Error ${res.status} del servidor`);
      }
      const data = await res.json();
      if (stream) render(data);   // si ya se detuvo el monitoreo, se ignora
    } catch (err) {
      if (stream) setStatus(err.message || "Error de conexión", "warning");
    } finally {
      busy = false;
    }
  }

  /* ---------- Historial ---------- */

  async function loadHistory() {
    try {
      const res = await fetch(HISTORY_URL);
      if (!res.ok) return;
      const data = await res.json();
      const body = $("history-body");
      body.replaceChildren();

      if (data.events.length === 0) {
        const row = body.insertRow();
        const cell = row.insertCell();
        cell.colSpan = 5;
        cell.className = "text-muted";
        cell.textContent = "Sin eventos todavía";
        return;
      }

      data.events.slice(-10).reverse().forEach((e) => {
        const row = body.insertRow();
        row.insertCell().textContent = new Date(e.timestamp).toLocaleTimeString("es-CO");
        row.insertCell().textContent = e.eye_state === "closed" ? "Cerrados" : "Abiertos";
        row.insertCell().textContent = e.ear_ratio ?? "—";
        row.insertCell().textContent = e.yawning ? "Sí" : "No";
        row.insertCell().textContent = e.risk_level;
      });
    } catch (_) {
      /* el historial es secundario: si falla, no interrumpe el monitoreo */
    }
  }

  /* ---------- Iniciar / detener ---------- */

  async function start() {
    btnStart.disabled = true;
    try {
      // El navegador solo deja sonar audio después de una acción del usuario
      audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
      await audioCtx.resume();

      setStatus("Conectando con el servidor (puede tardar si estaba dormido)…", "info");
      let health;
      try {
        const res = await fetch(HEALTH_URL);
        health = await res.json();
      } catch (_) {
        throw new Error("No se pudo conectar con el servidor. Intenta de nuevo en un momento.");
      }
      if (!health.model_loaded) {
        throw new Error("El modelo de IA no está cargado en el servidor.");
      }

      stream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: "user", width: { ideal: 640 }, height: { ideal: 480 } },
        audio: false,
      });
      video.srcObject = stream;

      closedStreak = 0;
      wasFatigue = false;
      setStatus("Monitoreando…", "success");
      btnStop.disabled = false;
      timer = setInterval(tick, INTERVAL_MS);
    } catch (err) {
      let message = err.message;
      if (err.name === "NotAllowedError") message = "Permiso de cámara denegado.";
      if (err.name === "NotFoundError") message = "No se encontró ninguna cámara.";
      setStatus(message, "danger");
      btnStart.disabled = false;
    }
  }

  function stop() {
    clearInterval(timer);
    timer = null;
    if (stream) stream.getTracks().forEach((t) => t.stop());
    stream = null;
    video.srcObject = null;
    closedStreak = 0;
    wasFatigue = false;
    showAlert(false);
    setRisk(null);
    setValues({ eye: "—", ear: "—", mar: "—", yawn: "—", conf: "—" });
    setStatus("Monitoreo detenido", "secondary");
    btnStart.disabled = false;
    btnStop.disabled = true;
  }

  btnStart.addEventListener("click", start);
  btnStop.addEventListener("click", stop);
  btnHistory.addEventListener("click", loadHistory);
  loadHistory();
})();