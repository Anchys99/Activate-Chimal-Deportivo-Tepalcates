/* =====================================================================
   Activate + Chimal · Contador automático de pasos (mejora futura 1)

   Usa el acelerómetro del celular (evento "devicemotion") y detecta un paso
   cuando la aceleración sube por encima de su promedio reciente. Es una
   estimación sencilla: la captura manual sigue siendo la opción principal.
   ===================================================================== */
(function () {
  "use strict";
  var boton = document.getElementById("btn-contador");
  if (!boton) return;

  var salida = document.getElementById("contador-valor");
  var guardar = document.getElementById("btn-guardar-contador");
  var campo = document.getElementById("cantidad");
  var formulario = campo ? campo.form : null;

  var pasos = 0, activo = false, base = 9.8, ultimo = 0;
  var UMBRAL = 1.6;        // cuánto debe superar la aceleración al promedio (m/s²)
  var PAUSA_MS = 350;      // tiempo mínimo entre pasos para no contar de más

  /** Cada lectura del acelerómetro: busca un "golpe" de paso. */
  function alMovimiento(e) {
    var a = e.accelerationIncludingGravity;
    if (!a) return;
    var m = Math.sqrt(a.x * a.x + a.y * a.y + a.z * a.z);
    base = base * 0.9 + m * 0.1;                 // promedio móvil (filtra la gravedad)
    var ahora = Date.now();
    if (m - base > UMBRAL && ahora - ultimo > PAUSA_MS) {
      pasos++; ultimo = ahora; salida.textContent = pasos;
    }
  }

  /** Empieza a escuchar el sensor (iOS pide permiso explícito). */
  function iniciar() {
    window.addEventListener("devicemotion", alMovimiento);
    activo = true; boton.textContent = "Detener contador";
  }

  boton.addEventListener("click", function () {
    if (activo) {
      window.removeEventListener("devicemotion", alMovimiento);
      activo = false; boton.textContent = "Reanudar contador"; return;
    }
    if (typeof DeviceMotionEvent === "undefined") {
      salida.textContent = "Tu dispositivo no tiene acelerómetro. Usa la captura manual."; return;
    }
    if (typeof DeviceMotionEvent.requestPermission === "function") {
      DeviceMotionEvent.requestPermission().then(function (r) {
        if (r === "granted") iniciar(); else salida.textContent = "Permiso denegado.";
      });
    } else { iniciar(); }
  });

  // Pasa los pasos contados al formulario y lo envía (así también suena el "¡yei!").
  if (guardar && formulario) {
    guardar.addEventListener("click", function () {
      if (pasos < 1) { salida.textContent = "Aún no hay pasos que guardar."; return; }
      campo.value = pasos;
      if (formulario.requestSubmit) formulario.requestSubmit(); else formulario.submit();
    });
  }
})();
