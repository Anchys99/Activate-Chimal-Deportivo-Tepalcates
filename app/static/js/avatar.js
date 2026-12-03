/* =====================================================================
   Activate + Chimal · Avatar en <canvas> (Función 14)

   - Dibuja el personaje por capas: cabello (atrás), piernas, calzado,
     cuello, ropa, brazos, cabeza, cara y cabello (frente).
   - Se muestra en TODA la app (barra superior, inicio, perfil, clasificación),
     no solo en el editor.
   - Exporta el avatar a PDF (sin librerías: el PDF se arma a mano) y a PNG.
   - decirYei(): el avatar dice "¡yei!" cada vez que se registra un avance.
   ===================================================================== */
(function (global) {
  "use strict";

  // Tamaño lógico del dibujo. El <canvas> se escala a su tamaño real.
  var ANCHO = 240, ALTO = 320;

  // Avatar que se usa si falta información.
  var PREDETERMINADO = {
    piel: "#ecc19b",
    cabello: { estilo: "corto", color: "#2b1a14" },
    ropa: { estilo: "deportiva", color: "#6b1f33" },
    calzado: { estilo: "tenis", color: "#222222" }
  };

  /* ---------- Utilidades de color y trazo ---------- */

  /** Multiplica los canales RGB de un color #rrggbb por `f` (f<1 oscurece). */
  function oscurecer(hex, f) {
    var n = parseInt(hex.slice(1), 16);
    var r = Math.min(255, Math.round(((n >> 16) & 255) * f));
    var g = Math.min(255, Math.round(((n >> 8) & 255) * f));
    var b = Math.min(255, Math.round((n & 255) * f));
    return "rgb(" + r + "," + g + "," + b + ")";
  }

  /** Dibuja un rectángulo redondeado (no depende de ctx.roundRect). */
  function rr(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  /** Combina la configuración recibida con el avatar predeterminado. */
  function completar(cfg) {
    cfg = cfg || {};
    return {
      piel: cfg.piel || PREDETERMINADO.piel,
      cabello: Object.assign({}, PREDETERMINADO.cabello, cfg.cabello),
      ropa: Object.assign({}, PREDETERMINADO.ropa, cfg.ropa),
      calzado: Object.assign({}, PREDETERMINADO.calzado, cfg.calzado)
    };
  }

  /* ---------- Capas de dibujo ---------- */

  /** Cabello que va DETRÁS del cuerpo (largo y coleta). */
  function cabelloAtras(ctx, c) {
    ctx.fillStyle = c.cabello.color;
    if (c.cabello.estilo === "largo") {
      rr(ctx, 70, 52, 100, 156, 36); ctx.fill();
    } else if (c.cabello.estilo === "coleta") {
      ctx.save();
      ctx.translate(174, 86); ctx.rotate(0.35);
      ctx.beginPath(); ctx.ellipse(0, 0, 15, 38, 0, 0, Math.PI * 2); ctx.fill();
      ctx.restore();
    }
  }

  /** Piernas, pantalón o short, según el estilo de ropa. */
  function piernas(ctx, c) {
    var largo = c.ropa.estilo !== "playera";          // sudadera y deportiva llevan pantalón largo
    var pantalon = oscurecer(c.ropa.color, 0.62);
    [90, 122].forEach(function (x) {
      ctx.fillStyle = oscurecer(c.piel, 0.97);
      rr(ctx, x, 228, 28, 66, 10); ctx.fill();         // pierna (piel)
      ctx.fillStyle = pantalon;
      rr(ctx, x - 1, 228, 30, largo ? 64 : 34, 10); ctx.fill();   // pantalón / short
    });
  }

  /** Calzado: tenis, botines o sandalias. */
  function calzado(ctx, c) {
    [84, 118].forEach(function (x) {
      var col = c.calzado.color;
      if (c.calzado.estilo === "sandalias") {
        ctx.fillStyle = oscurecer(c.piel, 0.97);
        rr(ctx, x, 292, 38, 12, 6); ctx.fill();         // pie visible
        ctx.fillStyle = col;
        ctx.fillRect(x + 8, 290, 6, 14); ctx.fillRect(x + 22, 290, 6, 14);  // correas
        rr(ctx, x - 1, 303, 40, 5, 2); ctx.fill();       // suela
      } else {
        ctx.fillStyle = col;
        rr(ctx, x, 286, 38, 20, 9); ctx.fill();          // zapato
        ctx.fillStyle = "#f3ebe0";
        ctx.fillRect(x, 301, 38, 5);                     // suela clara
        if (c.calzado.estilo === "botines") {            // tacos
          ctx.fillStyle = "#333";
          [x + 5, x + 17, x + 29].forEach(function (t) { ctx.fillRect(t, 306, 4, 4); });
        } else {                                         // agujetas del tenis
          ctx.strokeStyle = "#f3ebe0"; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(x + 14, 290); ctx.lineTo(x + 26, 290);
          ctx.moveTo(x + 14, 295); ctx.lineTo(x + 26, 295); ctx.stroke();
        }
      }
    });
  }

  /** Cuello y torso con la ropa elegida. */
  function torso(ctx, c) {
    var ropa = c.ropa;
    ctx.fillStyle = oscurecer(c.piel, 0.92);
    ctx.fillRect(108, 120, 24, 28);                      // cuello

    ctx.fillStyle = ropa.color;
    rr(ctx, 82, 138, 76, 100, 16); ctx.fill();           // torso

    if (ropa.estilo === "sudadera") {
      ctx.fillStyle = oscurecer(ropa.color, 0.82);
      rr(ctx, 98, 196, 44, 26, 8); ctx.fill();           // bolsillo canguro
      ctx.strokeStyle = oscurecer(ropa.color, 0.7); ctx.lineWidth = 5;
      ctx.beginPath(); ctx.arc(120, 138, 22, 0.1 * Math.PI, 0.9 * Math.PI); ctx.stroke();  // capucha
    } else if (ropa.estilo === "deportiva") {
      ctx.fillStyle = "#f3ebe0";
      ctx.fillRect(116, 148, 8, 90);                     // franja central
      ctx.fillRect(86, 160, 4, 78); ctx.fillRect(150, 160, 4, 78);  // franjas laterales
    } else {                                             // playera: cuello redondo
      ctx.fillStyle = oscurecer(ropa.color, 0.78);
      ctx.beginPath(); ctx.arc(120, 138, 17, 0, Math.PI); ctx.fill();
      ctx.fillStyle = oscurecer(c.piel, 0.92);
      ctx.beginPath(); ctx.arc(120, 138, 11, 0, Math.PI); ctx.fill();
    }
  }

  /** Un brazo: ángulo 0 = hacia abajo. Se gira desde el hombro. */
  function brazo(ctx, c, hx, hy, angulo) {
    var manga = c.ropa.estilo === "sudadera" ? 80 : 34;  // sudadera = manga larga
    ctx.save();
    ctx.translate(hx, hy); ctx.rotate(angulo);
    ctx.fillStyle = oscurecer(c.piel, 0.97);
    rr(ctx, -10, 0, 20, 82, 10); ctx.fill();             // brazo
    ctx.beginPath(); ctx.arc(0, 84, 11, 0, Math.PI * 2); ctx.fill();   // mano
    ctx.fillStyle = c.ropa.color;
    rr(ctx, -11, -2, 22, manga, 10); ctx.fill();         // manga
    ctx.restore();
  }

  /** Cabeza, orejas y cara. Si `celebrar` es true la cara se ve feliz y la boca se abre. */
  function cabeza(ctx, c, celebrar) {
    ctx.fillStyle = c.piel;
    ctx.beginPath(); ctx.arc(76, 92, 8, 0, Math.PI * 2); ctx.arc(164, 92, 8, 0, Math.PI * 2); ctx.fill(); // orejas
    ctx.beginPath(); ctx.arc(120, 88, 44, 0, Math.PI * 2); ctx.fill();   // cabeza

    // mejillas
    ctx.fillStyle = "rgba(190,70,80,.22)";
    ctx.beginPath(); ctx.arc(95, 104, 7, 0, Math.PI * 2); ctx.arc(145, 104, 7, 0, Math.PI * 2); ctx.fill();

    // ojos
    ctx.strokeStyle = "#2a1a1e"; ctx.fillStyle = "#2a1a1e"; ctx.lineWidth = 3; ctx.lineCap = "round";
    if (celebrar) {                                       // ojos felices ^ ^
      ctx.beginPath(); ctx.arc(106, 92, 5, Math.PI, 0); ctx.stroke();
      ctx.beginPath(); ctx.arc(134, 92, 5, Math.PI, 0); ctx.stroke();
    } else {
      ctx.beginPath(); ctx.ellipse(106, 90, 4.2, 5.4, 0, 0, Math.PI * 2);
      ctx.ellipse(134, 90, 4.2, 5.4, 0, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "#fff";
      ctx.beginPath(); ctx.arc(107.5, 88, 1.4, 0, Math.PI * 2); ctx.arc(135.5, 88, 1.4, 0, Math.PI * 2); ctx.fill();
    }

    // boca
    if (celebrar) {                                       // boca abierta: "¡yei!"
      ctx.fillStyle = "#5a1a28";
      ctx.beginPath(); ctx.ellipse(120, 105, 13, 11, 0, 0, Math.PI); ctx.fill();
      ctx.fillStyle = "#d9697a";
      ctx.beginPath(); ctx.ellipse(120, 112, 7, 4, 0, 0, Math.PI * 2); ctx.fill();
    } else {                                              // sonrisa tranquila
      ctx.strokeStyle = "#7a2d3a";
      ctx.beginPath(); ctx.arc(120, 100, 12, 0.18 * Math.PI, 0.82 * Math.PI); ctx.stroke();
    }
  }

  /** Cabello que va ENCIMA de la cabeza (flequillo / gorro de pelo). */
  function cabelloFrente(ctx, c) {
    var estilo = c.cabello.estilo, col = c.cabello.color, bajo = 64;
    ctx.fillStyle = col;
    if (estilo === "rizado") {                            // nube de rizos
      for (var i = 0; i <= 6; i++) {
        var a = Math.PI + i * (Math.PI / 6);
        ctx.beginPath(); ctx.arc(120 + 49 * Math.cos(a), 88 + 49 * Math.sin(a), 13, 0, Math.PI * 2); ctx.fill();
      }
      bajo = 60;
    } else if (estilo === "rapado") {
      bajo = 50; ctx.fillStyle = oscurecer(col, 0.9);
    }
    ctx.beginPath();                                      // casquete de cabello
    ctx.moveTo(73, 90); ctx.arc(120, 88, 47, Math.PI, 2 * Math.PI); ctx.lineTo(167, 90);
    ctx.quadraticCurveTo(150, bajo, 120, bajo); ctx.quadraticCurveTo(90, bajo, 73, 90);
    ctx.closePath(); ctx.fill();
    if (estilo === "largo") {                             // mechones laterales
      rr(ctx, 72, 70, 14, 62, 7); ctx.fill(); rr(ctx, 154, 70, 14, 62, 7); ctx.fill();
    } else if (estilo === "coleta") {                     // liga de la coleta
      ctx.fillStyle = "#6b1f33"; ctx.beginPath(); ctx.arc(163, 70, 5, 0, Math.PI * 2); ctx.fill();
    }
  }

  /* ---------- Función principal de dibujo ---------- */

  /**
   * Dibuja el avatar en un canvas.
   * @param {HTMLCanvasElement} canvas
   * @param {Object} cfg   {piel, cabello:{estilo,color}, ropa:{...}, calzado:{...}}
   * @param {Object} [opc] {celebrar:bool, fondo:"#hex", recorte:"busto"|"completo"}
   */
  function dibujar(canvas, cfg, opc) {
    opc = opc || {};
    var c = completar(cfg), ctx = canvas.getContext("2d");
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    if (opc.fondo) { ctx.fillStyle = opc.fondo; ctx.fillRect(0, 0, canvas.width, canvas.height); }

    // "busto" muestra solo cabeza y hombros (ideal para miniaturas)
    var R = opc.recorte === "busto" ? { x: 40, y: 22, w: 160, h: 160 } : { x: 0, y: 0, w: ANCHO, h: ALTO };
    var s = Math.min(canvas.width / R.w, canvas.height / R.h);
    ctx.setTransform(s, 0, 0, s, (canvas.width - R.w * s) / 2 - R.x * s, (canvas.height - R.h * s) / 2 - R.y * s);

    ctx.fillStyle = "rgba(0,0,0,.10)";                    // sombra en el piso
    ctx.beginPath(); ctx.ellipse(120, 309, 54, 7, 0, 0, Math.PI * 2); ctx.fill();

    cabelloAtras(ctx, c);
    piernas(ctx, c);
    calzado(ctx, c);
    torso(ctx, c);
    var arriba = !!opc.celebrar;                          // al celebrar, brazos arriba
    brazo(ctx, c, 86, 152, arriba ? 2.5 : 0.14);
    brazo(ctx, c, 154, 152, arriba ? -2.5 : -0.14);
    cabeza(ctx, c, arriba);
    cabelloFrente(ctx, c);
  }

  /* ---------- Avatares en la página (fuera del editor) ---------- */

  /** Dibuja todos los <canvas data-avatar='{...}'> de la página. */
  function iniciarAvatares() {
    document.querySelectorAll("canvas[data-avatar]").forEach(function (canvas) {
      var cfg;
      try { cfg = JSON.parse(canvas.getAttribute("data-avatar")); } catch (e) { cfg = null; }
      dibujar(canvas, cfg, { recorte: canvas.getAttribute("data-recorte") || "completo" });
    });
  }

  /* ---------- "¡Yei!": voz y animación del avatar ---------- */

  /** Sonido de respaldo (dos notas ascendentes) por si el navegador no tiene voz. */
  function sonidoAlegre() {
    try {
      var AC = global.AudioContext || global.webkitAudioContext;
      if (!AC) return;
      var ac = new AC(), t = ac.currentTime;
      [660, 880].forEach(function (f, i) {
        var o = ac.createOscillator(), g = ac.createGain();
        o.type = "triangle"; o.frequency.value = f;
        g.gain.setValueAtTime(0.0001, t + i * 0.12);
        g.gain.exponentialRampToValueAtTime(0.12, t + i * 0.12 + 0.02);
        g.gain.exponentialRampToValueAtTime(0.0001, t + i * 0.12 + 0.18);
        o.connect(g); g.connect(ac.destination);
        o.start(t + i * 0.12); o.stop(t + i * 0.12 + 0.2);
      });
    } catch (e) { /* sin audio: no pasa nada */ }
  }

  /** El avatar dice "¡Yei!" con la voz del navegador (tono agudo y alegre). */
  function decirYei() {
    sonidoAlegre();
    if (!("speechSynthesis" in global)) return;
    try {
      global.speechSynthesis.cancel();
      var voz = new SpeechSynthesisUtterance("¡Yei!");
      voz.lang = "es-MX"; voz.pitch = 1.9; voz.rate = 1.05; voz.volume = 1;
      var voces = global.speechSynthesis.getVoices();
      var es = voces.filter(function (v) { return /^es[-_]MX/i.test(v.lang); })[0] ||
               voces.filter(function (v) { return /^es/i.test(v.lang); })[0];
      if (es) voz.voice = es;
      global.speechSynthesis.speak(voz);
    } catch (e) { /* sin voz: queda el sonido de respaldo */ }
  }

  /**
   * Celebración: brazos arriba, boca abierta, salto y burbuja "¡Yei!".
   * @param {Object} [opc] {sonido:true|false}
   */
  function celebrar(opc) {
    opc = opc || {};
    if (opc.sonido !== false) decirYei();

    var propios = document.querySelectorAll("canvas[data-avatar-propio]");
    propios.forEach(function (canvas) {
      var cfg; try { cfg = JSON.parse(canvas.getAttribute("data-avatar")); } catch (e) { cfg = null; }
      var o = { recorte: canvas.getAttribute("data-recorte") || "completo", celebrar: true };
      dibujar(canvas, cfg, o);
      canvas.classList.add("celebrando");
      setTimeout(function () {
        o.celebrar = false; dibujar(canvas, cfg, o); canvas.classList.remove("celebrando");
      }, 1500);
    });

    var burbuja = document.createElement("div");
    burbuja.className = "burbuja-yei"; burbuja.textContent = "¡Yei!";
    document.body.appendChild(burbuja);
    setTimeout(function () { burbuja.remove(); }, 1500);
  }

  /* ---------- Exportar a PDF y PNG ---------- */

  /**
   * Arma un PDF de una página con el avatar (imagen JPEG) y un título.
   * No usa librerías: escribe los objetos PDF y la tabla de referencias a mano.
   * @returns {Blob} archivo application/pdf
   */
  function crearPdf(jpeg, ancho, alto, titulo) {
    var enc = new TextEncoder(), partes = [], largo = 0, desplaz = [];
    function agregar(x) { var b = typeof x === "string" ? enc.encode(x) : x; partes.push(b); largo += b.length; }
    function objeto(n) { desplaz[n] = largo; agregar(n + " 0 obj\n"); }

    var pagW = 595, pagH = 842;                           // tamaño A4 en puntos
    var w = 300, h = w * alto / ancho, x = (pagW - w) / 2, y = pagH - 150 - h;
    var texto = titulo.replace(/[^\x20-\x7E]/g, "").replace(/[()\\]/g, "");   // solo ASCII seguro

    agregar("%PDF-1.4\n");
    objeto(1); agregar("<< /Type /Catalog /Pages 2 0 R >>\nendobj\n");
    objeto(2); agregar("<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n");
    objeto(3); agregar("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 " + pagW + " " + pagH + "] " +
      "/Resources << /XObject << /Im0 4 0 R >> /Font << /F1 6 0 R >> >> /Contents 5 0 R >>\nendobj\n");
    objeto(4); agregar("<< /Type /XObject /Subtype /Image /Width " + ancho + " /Height " + alto +
      " /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length " + jpeg.length + " >>\nstream\n");
    agregar(jpeg); agregar("\nendstream\nendobj\n");
    var contenido = "BT /F1 24 Tf 60 " + (pagH - 80) + " Td (" + texto + ") Tj ET\n" +
                    "q " + w + " 0 0 " + h + " " + x + " " + y + " cm /Im0 Do Q\n";
    objeto(5); agregar("<< /Length " + contenido.length + " >>\nstream\n" + contenido + "endstream\nendobj\n");
    objeto(6); agregar("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>\nendobj\n");

    var inicioXref = largo, tabla = "xref\n0 7\n0000000000 65535 f \n";
    for (var n = 1; n <= 6; n++) tabla += String(desplaz[n]).padStart(10, "0") + " 00000 n \n";
    agregar(tabla);
    agregar("trailer\n<< /Size 7 /Root 1 0 R >>\nstartxref\n" + inicioXref + "\n%%EOF");
    return new Blob(partes, { type: "application/pdf" });
  }

  /** Descarga un Blob con el nombre indicado. */
  function descargar(blob, nombre) {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob); a.download = nombre;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
  }

  /** Dibuja el avatar en un canvas grande y devuelve el canvas (fondo beige). */
  function canvasGrande(cfg) {
    var c = document.createElement("canvas");
    c.width = 720; c.height = 960;
    dibujar(c, cfg, { fondo: "#efe4d3" });
    return c;
  }

  /** Descarga el avatar como PDF. */
  function exportarPdf(cfg) {
    var url = canvasGrande(cfg).toDataURL("image/jpeg", 0.92);
    var binario = atob(url.split(",")[1]), bytes = new Uint8Array(binario.length);
    for (var i = 0; i < binario.length; i++) bytes[i] = binario.charCodeAt(i);
    descargar(crearPdf(bytes, 720, 960, "Mi avatar - Activate + Chimal"), "mi-avatar-activate-chimal.pdf");
  }

  /** Descarga el avatar como imagen PNG. */
  function exportarPng(cfg) {
    canvasGrande(cfg).toBlob(function (blob) { descargar(blob, "mi-avatar-activate-chimal.png"); }, "image/png");
  }

  /* ---------- Editor de avatar (página /avatar/) ---------- */

  /** Construye los selectores y conecta los botones del editor. */
  function iniciarEditor() {
    var raiz = document.getElementById("editor-avatar");
    if (!raiz) return;

    var opciones = JSON.parse(raiz.getAttribute("data-opciones"));
    var cfg = completar(JSON.parse(raiz.getAttribute("data-actual")));
    var lienzo = document.getElementById("lienzo-avatar");
    var estado = document.getElementById("estado-avatar");
    var panel = document.getElementById("panel-opciones");

    function repintar() { dibujar(lienzo, cfg, { fondo: "#efe4d3" }); }

    /** Crea una fila de círculos de color. */
    function colores(titulo, lista, actual, alElegir) {
      var bloque = document.createElement("div");
      bloque.innerHTML = "<h3>" + titulo + "</h3>";
      var caja = document.createElement("div"); caja.className = "opciones";
      lista.forEach(function (color) {
        var b = document.createElement("button");
        b.type = "button"; b.className = "muestra" + (color === actual() ? " activa" : "");
        b.style.background = color; b.setAttribute("aria-label", "Color " + color);
        b.onclick = function () {
          alElegir(color);
          Array.prototype.forEach.call(caja.children, function (x) { x.classList.remove("activa"); });
          b.classList.add("activa"); repintar();
        };
        caja.appendChild(b);
      });
      bloque.appendChild(caja); panel.appendChild(bloque);
    }

    /** Crea una fila de botones de estilo. */
    function estilos(titulo, lista, actual, alElegir) {
      var bloque = document.createElement("div");
      bloque.innerHTML = "<h3>" + titulo + "</h3>";
      var caja = document.createElement("div"); caja.className = "opciones";
      lista.forEach(function (nombre) {
        var b = document.createElement("button");
        b.type = "button"; b.className = "estilo" + (nombre === actual() ? " activo" : ""); b.textContent = nombre;
        b.onclick = function () {
          alElegir(nombre);
          Array.prototype.forEach.call(caja.children, function (x) { x.classList.remove("activo"); });
          b.classList.add("activo"); repintar();
        };
        caja.appendChild(b);
      });
      bloque.appendChild(caja); panel.appendChild(bloque);
    }

    colores("Piel", opciones.piel, function () { return cfg.piel; }, function (c) { cfg.piel = c; });
    estilos("Cabello", opciones.cabello.estilos, function () { return cfg.cabello.estilo; }, function (e) { cfg.cabello.estilo = e; });
    colores("Color de cabello", opciones.cabello.colores, function () { return cfg.cabello.color; }, function (c) { cfg.cabello.color = c; });
    estilos("Ropa", opciones.ropa.estilos, function () { return cfg.ropa.estilo; }, function (e) { cfg.ropa.estilo = e; });
    colores("Color de ropa", opciones.ropa.colores, function () { return cfg.ropa.color; }, function (c) { cfg.ropa.color = c; });
    estilos("Calzado", opciones.calzado.estilos, function () { return cfg.calzado.estilo; }, function (e) { cfg.calzado.estilo = e; });
    colores("Color de calzado", opciones.calzado.colores, function () { return cfg.calzado.color; }, function (c) { cfg.calzado.color = c; });

    repintar();

    // Guardar en la base de datos (POST JSON con token CSRF)
    document.getElementById("btn-guardar-avatar").onclick = function () {
      var token = document.querySelector('meta[name="csrf-token"]').content;
      estado.textContent = "Guardando…";
      fetch(raiz.getAttribute("data-guardar"), {
        method: "POST", credentials: "same-origin",
        headers: { "Content-Type": "application/json", "X-CSRFToken": token },
        body: JSON.stringify(cfg)
      }).then(function (r) { return r.json(); }).then(function (res) {
        estado.textContent = res.mensaje;
        if (res.ok) {   // actualiza los avatares de la barra superior y del menú
          document.querySelectorAll("canvas[data-avatar-propio]").forEach(function (c) {
            c.setAttribute("data-avatar", JSON.stringify(cfg));
          });
          iniciarAvatares();
        }
      }).catch(function () { estado.textContent = "No se pudo guardar. Revisa tu conexión."; });
    };

    document.getElementById("btn-pdf-avatar").onclick = function () { exportarPdf(cfg); };
    document.getElementById("btn-png-avatar").onclick = function () { exportarPng(cfg); };
    document.getElementById("btn-yei-avatar").onclick = function () {
      celebrar({ sonido: true });
      dibujar(lienzo, cfg, { fondo: "#efe4d3", celebrar: true });
      lienzo.classList.add("celebrando");
      setTimeout(function () { repintar(); lienzo.classList.remove("celebrando"); }, 1500);
    };
  }

  /* ---------- Arranque ---------- */
  document.addEventListener("DOMContentLoaded", function () { iniciarAvatares(); iniciarEditor(); });

  // API pública para main.js y otras páginas
  global.AvatarChimal = { dibujar: dibujar, celebrar: celebrar, decirYei: decirYei,
                          exportarPdf: exportarPdf, exportarPng: exportarPng, crearPdf: crearPdf };
})(window);
