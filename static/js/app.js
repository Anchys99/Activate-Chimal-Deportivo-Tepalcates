document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("form").forEach((formulario) => {
    formulario.addEventListener("submit", () => {
      const boton = formulario.querySelector('button[type="submit"], button:not([type])');
      if (boton) {
        boton.disabled = true;
        boton.textContent = "Enviando...";
      }
    });
  });
});
