"""
Diagnóstico de la base de datos (Neon / PostgreSQL o SQLite).

Se usa con:   python -m flask --app run probar-bd

Comprueba, en orden: a qué base está conectada la app, si responde (y en cuánto tiempo),
si usa SSL, si existen las 9 tablas, en qué versión de migración está y si puede ESCRIBIR
(con una tabla temporal que se descarta: no toca tus datos).
"""
import time

from sqlalchemy import inspect, text

TABLAS_ESPERADAS = ["usuarios", "actividades", "pasos", "progreso_reto", "avatares",
                    "codigos_recuperacion", "mensajes", "novedades", "personal"]
MIGRACION_ESPERADA = "0002_agregar_sexo"


def ejecutar(engine, salida):
    """
    Corre las pruebas e imprime el resultado con la función `salida` (por ejemplo click.echo).
    Devuelve True si todo está bien.
    """
    todo_bien = True

    def ok(texto): salida("  [OK]    " + texto)
    def falla(texto):
        nonlocal todo_bien
        todo_bien = False
        salida("  [FALLA] " + texto)
    def aviso(texto): salida("  [AVISO] " + texto)

    motor = engine.url.get_backend_name()
    destino = engine.url.render_as_string(hide_password=True)   # nunca imprime la contraseña
    salida("Base de datos configurada: " + destino)
    if motor == "sqlite":
        aviso("Estás usando SQLite LOCAL, no Neon. Revisa que DATABASE_URL esté en tu .env y empiece con postgresql://")
    elif "neon.tech" in (engine.url.host or ""):
        ok("El servidor es de Neon (" + engine.url.host + ")")
    else:
        aviso("El servidor no parece de Neon: " + str(engine.url.host))
    if engine.url.host and "-pooler" in engine.url.host:
        aviso("Usas la conexión con pooler; para migraciones se recomienda la conexión directa (sin -pooler).")

    # 1) Conexión y tiempo de respuesta
    try:
        t0 = time.perf_counter()
        with engine.connect() as con:
            if motor == "sqlite":
                version = "SQLite " + str(con.execute(text("select sqlite_version()")).scalar())
            else:
                version = str(con.execute(text("select version()")).scalar()).split(",")[0]
            ms = (time.perf_counter() - t0) * 1000
        ok(f"Conexión correcta: {version} ({ms:.0f} ms)")
        if ms > 3000:
            aviso("Tardó más de 3 s: puede ser que Neon estuviera suspendido (la primera vez es normal). Repite el comando.")
    except Exception as error:   # noqa: BLE001
        falla("No se pudo conectar: " + str(error).strip().splitlines()[0][:200])
        salida("\nResultado: ATENCIÓN. Revisa la cadena DATABASE_URL (usuario, clave, ?sslmode=require).")
        return False

    # 2) SSL (solo PostgreSQL)
    if motor == "postgresql":
        try:
            with engine.connect() as con:
                usa_ssl = con.execute(text("select ssl from pg_stat_ssl where pid = pg_backend_pid()")).scalar()
            (ok if usa_ssl else aviso)("Conexión cifrada con SSL" if usa_ssl else "La conexión no usa SSL: agrega ?sslmode=require")
        except Exception:   # noqa: BLE001 - algunos planes no permiten consultar esta vista
            aviso("No se pudo comprobar SSL (no es un error).")

    # 3) Tablas
    insp = inspect(engine)
    existentes = set(insp.get_table_names())
    faltan = [t for t in TABLAS_ESPERADAS if t not in existentes]
    if faltan:
        falla("Faltan tablas: " + ", ".join(faltan) + ". Ejecuta: python -m flask --app run db upgrade")
    else:
        ok(f"Existen las {len(TABLAS_ESPERADAS)} tablas")

    # 4) Versión de migración
    if "alembic_version" in existentes:
        with engine.connect() as con:
            version_mig = con.execute(text("select version_num from alembic_version")).scalar()
        if version_mig == MIGRACION_ESPERADA:
            ok("Migración al día: " + version_mig)
        else:
            falla(f"Migración {version_mig}; se esperaba {MIGRACION_ESPERADA}. Ejecuta: python -m flask --app run db upgrade")
    else:
        aviso("No hay tabla alembic_version: ejecuta python -m flask --app run db upgrade")

    # 5) Columna agregada en la versión 2.1
    if "usuarios" in existentes and "sexo" not in {c["name"] for c in insp.get_columns("usuarios")}:
        falla("La tabla usuarios no tiene la columna sexo. Ejecuta: python -m flask --app run db upgrade")

    # 6) Cuántos registros hay
    if not faltan:
        with engine.connect() as con:
            cuentas = {t: con.execute(text(f"select count(*) from {t}")).scalar() for t in TABLAS_ESPERADAS}
        salida("  Registros: " + " · ".join(f"{t} {n}" for t, n in cuentas.items()))
        if cuentas["personal"] == 0:
            aviso("No hay cuentas del personal: ejecuta python -m flask --app run sembrar-personal")

    # 7) Prueba de escritura con una tabla temporal (se descarta; no toca tus datos)
    try:
        with engine.connect() as con:
            transaccion = con.begin()
            con.execute(text("create temporary table prueba_chimal (x integer)"))
            con.execute(text("insert into prueba_chimal (x) values (42)"))
            leido = con.execute(text("select x from prueba_chimal")).scalar()
            transaccion.rollback()
        (ok if leido == 42 else falla)("Escritura y lectura de prueba correctas (tabla temporal descartada)" if leido == 42 else "La lectura no coincide con lo escrito")
    except Exception as error:   # noqa: BLE001
        falla("No se pudo escribir: " + str(error).strip().splitlines()[0][:200])

    salida("\nResultado: " + ("TODO BIEN. La base de datos funciona correctamente." if todo_bien else "ATENCIÓN. Revisa los puntos marcados [FALLA]."))
    return todo_bien
