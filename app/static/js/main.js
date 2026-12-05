/* =====================================================================
   Activate + Chimal · JavaScript general

   1. Menú lateral (hamburguesa).
   2. Avisos que se ocultan solos.
   3. "¡Yei!": al registrar un avance el avatar celebra y dice "yei".
   4. Calculadora manual de regla de tres (Estadísticas).
   ===================================================================== */
(function () {
  "use strict";

  /* ---------- 1. Menú lateral ---------- */
  var menu = document.getElementById("menu-lateral");
  var velo = document.getElementById("velo");

  /** Abre o cierra el menú lateral. */
  function alternarMenu(abrir) {
    if (!menu || !velo) return;
    menu.classList.toggle("abierto", abrir);
    velo.classList.toggle("abierto", abrir);
    document.body.style.overflow = abrir ? "hidden" : "";
  }
  var botonMenu = document.getElementById("btn-menu");
  if (botonMenu) botonMenu.addEventListener("click", function () { alternarMenu(true); });
  if (velo) velo.addEventListener("click", function () { alternarMenu(false); });
  document.querySelectorAll("[data-cerrar-menu]").forEach(function (el) {
    el.addEventListener("click", function () { alternarMenu(false); });
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") alternarMenu(false); });

  /* ---------- 2. Avisos temporales ---------- */
  setTimeout(function () {
    document.querySelectorAll(".aviso").forEach(function (a) { a.style.display = "none"; });
  }, 7000);

  /* ---------- 3. ¡Yei! al registrar un avance ---------- */
  var MARCA = "yei_sonado";   // evita repetir el sonido al cargar la página siguiente

  /**
   * Los formularios con data-avance (reto, pasos, actividad) reproducen el
   * "¡yei!" en el MISMO momento del clic (así el navegador permite el audio)
   * y envían el formulario un instante después.
   */
  document.addEventListener("submit", function (ev) {
    var form = ev.target;
    if (!form.matches || !form.matches("form[data-avance]")) return;
    if (!form.checkValidity()) return;          // deja que el navegador marque los errores
    ev.preventDefault();
    var boton = form.querySelector("button[type=submit]");
    if (boton) boton.disabled = true;
    try { sessionStorage.setItem(MARCA, "1"); } catch (e) { /* modo privado */ }
    if (window.AvatarChimal) window.AvatarChimal.celebrar({ sonido: true });
    setTimeout(function () { form.submit(); }, 900);
  });

  // Al cargar la página tras un avance: el avatar vuelve a celebrar (sin repetir el sonido).
  document.addEventListener("DOMContentLoaded", function () {
    if (document.body.getAttribute("data-yei") !== "1" || !window.AvatarChimal) return;
    var yaSono = false;
    try { yaSono = sessionStorage.getItem(MARCA) === "1"; sessionStorage.removeItem(MARCA); } catch (e) {}
    window.AvatarChimal.celebrar({ sonido: !yaSono });
  });

  /* ---------- 5. Mostrar / ocultar contraseña ----------
     Permite ver lo que se escribe para comprobar que es la contraseña que se quiere guardar. */
  document.querySelectorAll('input[type="password"]').forEach(function (campo) {
    var caja = document.createElement("div");
    caja.className = "campo-clave";
    campo.parentNode.insertBefore(caja, campo);
    caja.appendChild(campo);
    var ojo = document.createElement("button");
    ojo.type = "button"; ojo.className = "ojo"; ojo.textContent = "Mostrar";
    ojo.setAttribute("aria-label", "Mostrar u ocultar la contraseña");
    ojo.addEventListener("click", function () {
      var visible = campo.type === "text";
      campo.type = visible ? "password" : "text";
      ojo.textContent = visible ? "Mostrar" : "Ocultar";
    });
    caja.appendChild(ojo);
  });

  /* ---------- 4. Calculadora manual de regla de tres ---------- */
  var calc = document.getElementById("calc-tres");
  if (calc) {
    calc.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var a = parseFloat(calc.elements.a.value);   // valor que corresponde a 100 %
      var c = parseFloat(calc.elements.c.value);   // valor que queremos convertir
      var salida = document.getElementById("calc-resultado");
      if (!(a > 0) || isNaN(c)) { salida.textContent = "Escribe números válidos (la meta debe ser mayor que 0)."; return; }
      var x = (100 * c) / a;                       // x = (B × C) ÷ A con B = 100
      salida.textContent = "Si " + a + " = 100 %, entonces " + c + " = (100 × " + c + ") ÷ " + a +
                           " = " + (Math.round(x * 10) / 10) + " %";
    });
  }
})();
