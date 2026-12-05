# Activate + Chimal · *Muévete a tu ritmo*

Aplicación web (Flask) para mantenerte en movimiento, cumplir retos diarios y llevar el registro de tu progreso.
Diseño minimalista en rojo vino y beige, pensado primero para celular.

## Tecnologías
Flask · Flask-SQLAlchemy · **Flask-Migrate** · Flask-WTF (formularios) · PostgreSQL (Render) / SQLite (local) · Canvas HTML5 · gunicorn

## Ejecutar en tu computadora (Windows / PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1          # si lo bloquea: Set-ExecutionPolicy -Scope Process Bypass
python -m pip install -r requirements.txt
copy .env.example .env
python -m flask --app run db upgrade        # crea/actualiza las tablas (migraciones 0001 y 0002)
python -m flask --app run sembrar-personal  # da de alta al personal autorizado
python run.py                               # http://127.0.0.1:5000
```
Mac/Linux: `source .venv/bin/activate` y `cp .env.example .env`.
Si cambias `models.py`: `python -m flask --app run db migrate -m "descripcion"` y luego `... db upgrade`.

**Contraseñas:** por seguridad se guardan cifradas (hash). Para desarrollo local, `CLAVE_EN_CLARO=1` en `.env` las guarda tal como se escriben
(se ignora en Render y no debe usarse con usuarios reales). Las cuentas con hash siguen funcionando.

**Comprobar una contraseña:** la base guarda solo el *hash* (nunca el texto escrito, por seguridad).
Para verificar que una clave coincide: `python -m flask --app run probar-clave correo@ejemplo.com`.

## Imágenes del deportivo y de los deportes
Copia tus fotos en `app/static/img/deportivo/` y `app/static/img/deportes/` con los nombres que indica el
`LEEME.txt` de cada carpeta (portada, áreas, un archivo por deporte). Mientras no existan, la app muestra un recuadro
punteado con el nombre esperado; al agregarlas aparecen solas, sin cambiar código.

## Usar Neon (PostgreSQL en la nube)
1. Crea una cuenta en https://neon.com y un proyecto nuevo (elige la región más cercana).
2. En el panel del proyecto pulsa **Connect** y copia la cadena de conexión (formato `postgresql://usuario:clave@ep-xxxx…neon.tech/neondb?sslmode=require`).
   Para empezar usa la conexión **directa** (sin `-pooler` en el nombre del servidor): sirve para la app y para las migraciones.
3. En local: pégala en tu `.env` como `DATABASE_URL=...` y ejecuta `python -m flask --app run db upgrade` y `python -m flask --app run sembrar-personal`.
4. En Render: al crear el servicio (Blueprint) o en **Environment**, pega la misma cadena en la variable `DATABASE_URL`.
5. Neon crea las tablas vacías: los datos de tu SQLite local **no** se copian automáticamente.

## Publicar en Render
1. Sube el proyecto a GitHub (ver abajo).
2. En Render: **New → Blueprint** y elige el repositorio. `render.yaml` crea el servicio web y la base PostgreSQL.
3. El build ejecuta `pip install`, `flask db upgrade` y `flask sembrar-personal` automáticamente.
4. (Opcional) Agrega `MAIL_SERVER`, `MAIL_USERNAME`, `MAIL_PASSWORD` para enviar los códigos de recuperación por correo real.
   Sin ellos la app funciona en modo demostración y muestra el código en pantalla.

## Subir a GitHub
```bash
git init && git add . && git commit -m "Activate + Chimal"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/TU_REPO.git
git push -u origin main
```
> `docs/infografias/` pesa ~100 MB; si GitHub lo rechaza, agrégala al `.gitignore`.

## Estructura
```
run.py · render.yaml · Procfile · requirements.txt
migrations/                  Flask-Migrate (esquema inicial 0001)
app/
  __init__.py  config.py  extensions.py  models.py  utilidades.py  comandos.py
  usuarios/      Cuenta y perfil (F1-F4) + registro de actividades (F8)
  actividad/     Deportes, objetivos, retos, pasos (F5-F7, F9)
  estadisticas/  Estadísticas con regla de tres (F10) e historial (F11)
  novedades/     Novedades deportivas (F12)
  comunidad/     Clasificación (F13)
  avatar/        Avatar en canvas (F14)
  informacion/   Prevención, contacto, tutorial (F15-F17) + fuentes bibliográficas
  personal/      Acceso y administración de novedades (F19-F21)
  servicios/     correo, límite de intentos, semilla del personal
  templates/ · static/ (css/chimal.css, js, img/deportivo, img/deportes)
docs/            Manual integral, lista de funciones e infografías
```

## Funciones de la lista de cotejo
| Módulo | Funciones | Dónde |
|---|---|---|
| Cuenta y perfil | 1 Registro (nombre, correo, edad, sexo femenino/masculino/neutro) · 2 Sesión · 3 Recuperación (código 6 dígitos, 15 min) · 4 Perfil/eliminar | `app/usuarios/` |
| Actividad y objetivos | 5 Deportes · 6 Objetivos (7 grupos de edad) · 7 Retos · 8 Actividades · 9 Pasos (6,000) | `app/actividad/`, `usuarios/routes.py` |
| Estadísticas | 10 Estadísticas · 11 Historial | `app/estadisticas/` |
| Comunidad | 12 Novedades · 13 Clasificación | `app/novedades/`, `app/comunidad/` |
| Avatar | 14 Capas de piel, cabello, ropa y calzado (canvas, guardado en BD, PDF/PNG) | `app/avatar/`, `static/js/avatar.js` |
| Información | 15 Prevención · 16 Contacto · 17 Tutorial · **Guía de vida saludable** (beneficios, fuentes oficiales y consejo de acudir con un profesional) | `app/informacion/` |
| Navegación | 18 Barra inferior + menú hamburguesa | `templates/base.html`, `components/` |
| Personal | 19 Acceso · 20 Administrar novedades · 21 Contenido | `app/personal/` |
| Mejoras futuras | Contador de pasos (`contador_pasos.js`) · Códigos por correo (`servicios/correo.py`) · Límite de intentos (`servicios/limite_intentos.py`) · Avatar completo en BD | incluidas |

## Guía de observación (partes de software)
13 Formularios en Flask → `*/forms.py` · 14 Base de datos → `models.py` + `migrations/` · 15 Desarrollo → toda la app ·
16 Render → `render.yaml` · 17 GitHub → sección anterior · 20 Documentación → `docs/` y este README.

## Diseño responsivo
`static/css/chimal.css` usa la paleta institucional (guinda, dorado, rojo, blanco, carbón) y se adapta a:
celular (barra inferior + menú ☰), tableta/laptop pequeña (barra inferior flotante) y computadora (≥1100 px, menú lateral fijo).

## Notas
- **Regla de tres:** `x = (B × C) ÷ A`. Ej.: 150 min = 100 % → 90 min = 60 %. Se usa en estadísticas, reto y pasos; la pantalla
  *Estadísticas* incluye además una calculadora manual.
- **“¡Yei!”:** al registrar actividad, pasos o repeticiones el avatar celebra y la voz del navegador dice “¡yei!”.
- **Fuentes:** el contenido de prevención y actividad física cita documentos oficiales de la Secretaría de Salud (ver `app/informacion/fuentes.py`).
- **Personal:** las contraseñas se guardan solo como hash (`app/servicios/semilla.py`). Cámbialas antes de publicar.
