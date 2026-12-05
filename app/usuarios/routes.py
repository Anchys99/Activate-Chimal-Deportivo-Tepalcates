"""
Rutas de cuenta y perfil (Funciones 1 a 4), inicio del usuario y registro de
actividades físicas (Función 8). Base: código del manual integral del proyecto.
"""
from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, session

from app.actividad.deportes import ACTIVIDADES, AREAS, area_de, met_de, nombres_actividades
from app.actividad.pasos import meta_pasos, pasos_de_hoy, porcentaje_meta
from app.actividad.retos import progreso_del_dia, rutina_del_dia
from app.extensions import db
from app.informacion.fuentes import CITA
from app.models import (Actividad, Avatar, CodigoRecuperacion, Novedad, Pasos,
                        ProgresoReto, Usuario)
from app.servicios import limite_intentos
from app.servicios.claves import preparar_clave, verificar_clave
from app.servicios.correo import correo_configurado, enviar_codigo
from app.utilidades import ahora, avisar_csrf, hoy, login_requerido, marcar_avance, usuario_actual
from .forms import (ActividadForm, EliminarCuentaForm, LoginForm, PerfilForm,
                    RecuperarForm, RegistroForm, VerificarForm)
from .recuperacion import consumir_codigo, generar_codigo

usuarios = Blueprint("usuarios", __name__, url_prefix="/usuarios")


# ---------------------------------------------------------------- Inicio
@usuarios.route("/")
@login_requerido
def inicio_usuarios():
    """Panel principal: resumen del día, accesos rápidos, novedades e historial reciente."""
    usuario = usuario_actual()
    _, rutina = rutina_del_dia(usuario)
    _, porcentaje_reto = progreso_del_dia(usuario.id, rutina)
    pasos = pasos_de_hoy(usuario.id)

    inicio_dia = datetime.combine(hoy(), datetime.min.time())
    minutos_hoy = sum(a.tiempo for a in Actividad.query.filter(
        Actividad.usuario_id == usuario.id, Actividad.fecha >= inicio_dia).all())

    historial = (Actividad.query.filter_by(usuario_id=usuario.id)
                 .order_by(Actividad.id.desc()).limit(5).all())
    novedades = (Novedad.query.filter_by(estado="publicada")
                 .order_by(Novedad.fecha_publicacion.desc()).limit(3).all())

    return render_template(
        "usuarios/inicio.html", nombre=usuario.nombre, porcentaje_reto=porcentaje_reto,
        pasos=pasos, meta_pasos=meta_pasos(), porcentaje_pasos=porcentaje_meta(pasos),
        minutos_hoy=minutos_hoy, historial=historial, novedades=novedades,
        areas=AREAS, area_de=area_de, cita=CITA)


# ------------------------------------------------- Registro de actividades
@usuarios.route("/seleccionar-actividad")
@login_requerido
def seleccionar_actividad():
    """Lista las actividades agrupadas por área para elegir cuál registrar."""
    return render_template("usuarios/seleccionar_actividad.html", areas=AREAS, actividades=ACTIVIDADES)


@usuarios.route("/actividad/<actividad>", methods=["GET", "POST"])
@login_requerido
def actividad(actividad):
    """
    Registra una actividad (Función 8). Las calorías se estiman con la fórmula:
        calorías = MET × 3.5 × peso(kg) ÷ 200 × minutos
    """
    usuario = usuario_actual()
    form = ActividadForm(deporte=actividad if actividad in nombres_actividades() else None)

    if form.validate_on_submit():
        peso = usuario.peso or 70   # si no hay peso se usa 70 kg
        calorias = round(met_de(form.deporte.data) * 3.5 * peso / 200 * form.tiempo.data, 1)
        db.session.add(Actividad(
            usuario_id=usuario.id, actividad=form.deporte.data, tiempo=form.tiempo.data,
            distancia=form.distancia.data, calorias=calorias, esfuerzo=form.esfuerzo.data,
            fecha=ahora()))
        db.session.commit()
        marcar_avance()   # el avatar celebra con "¡yei!"
        flash(f"Actividad registrada: {calorias} kcal estimadas.", "ok")
        return redirect("/usuarios/")
    return render_template("usuarios/actividad.html", form=form, actividad=actividad)


# ----------------------------------------------------------------- Perfil
@usuarios.route("/perfil")
@login_requerido
def ver_perfil():
    """Función 4: consulta del perfil."""
    return render_template("usuarios/perfil.html", usuario=usuario_actual())


@usuarios.route("/perfil/editar", methods=["GET", "POST"])
@login_requerido
def editar_perfil():
    """Función 4: actualización de datos personales."""
    usuario = usuario_actual()
    form = PerfilForm(obj=usuario, usuario_id=usuario.id)
    if form.validate_on_submit():
        usuario.nombre = form.nombre.data.strip()
        usuario.apellidos = form.apellidos.data.strip()
        usuario.correo = form.correo.data.strip().lower()
        usuario.edad = form.edad.data
        usuario.sexo = form.sexo.data
        usuario.peso = form.peso.data
        usuario.estatura = form.estatura.data
        usuario.frecuencia = form.frecuencia.data
        usuario.objetivo = form.objetivo.data
        db.session.commit()
        session["usuario_nombre"] = usuario.nombre
        flash("Perfil actualizado.", "ok")
        return redirect("/usuarios/perfil")
    return render_template("usuarios/editar_perfil.html", form=form)


@usuarios.route("/perfil/eliminar", methods=["GET", "POST"])
@login_requerido
def eliminar_cuenta():
    """Función 4: elimina la cuenta y todos sus datos tras confirmar con la contraseña."""
    usuario = usuario_actual()
    form = EliminarCuentaForm()
    if form.validate_on_submit():
        if not verificar_clave(usuario.contraseña, form.contrasena.data):
            form.contrasena.errors.append("Contraseña incorrecta.")
        else:
            for modelo in (Actividad, Pasos, ProgresoReto, Avatar, CodigoRecuperacion):
                modelo.query.filter_by(usuario_id=usuario.id).delete()
            db.session.delete(usuario)
            db.session.commit()
            session.clear()
            flash("Tu cuenta fue eliminada.", "ok")
            return redirect("/usuarios/registro")
    return render_template("usuarios/eliminar_cuenta.html", form=form)


# -------------------------------------------------- Registro y sesión
@usuarios.route("/registro", methods=["GET", "POST"])
def registro():
    """Función 1: alta de usuarios. La contraseña se guarda con hash (o tal cual en modo desarrollo)."""
    form = RegistroForm()
    if form.validate_on_submit():
        nuevo = Usuario(
            nombre=form.nombre.data.strip(), apellidos=form.apellidos.data.strip(),
            correo=form.correo.data.strip().lower(),
            contraseña=preparar_clave(form.contrasena.data),
            edad=form.edad.data, sexo=form.sexo.data, peso=form.peso.data, estatura=form.estatura.data,
            objetivo=form.objetivo.data, frecuencia=form.frecuencia.data)
        db.session.add(nuevo)
        db.session.commit()
        session.clear()
        session["usuario_id"] = nuevo.id
        session["usuario_nombre"] = nuevo.nombre
        flash("¡Bienvenido! Personaliza tu avatar para empezar.", "ok")
        return redirect("/avatar/")
    avisar_csrf(form)
    return render_template("registro/registro.html", form=form)


@usuarios.route("/login", methods=["GET", "POST"])
def login():
    """Función 2: inicio de sesión con límite de intentos (mejora futura 3)."""
    form = LoginForm()
    if form.validate_on_submit():
        correo = form.correo.data.strip().lower()
        espera = limite_intentos.minutos_restantes("u:" + correo)
        if espera:
            flash(f"Demasiados intentos. Intenta de nuevo en {espera} min.", "error")
            return render_template("login/login.html", form=form)

        # Búsqueda sin distinguir mayúsculas: también encuentra cuentas guardadas con otro formato
        usuario = Usuario.query.filter(db.func.lower(Usuario.correo) == correo).first()
        if usuario and verificar_clave(usuario.contraseña, form.contrasena.data):
            limite_intentos.limpiar("u:" + correo)
            session.clear()
            session["usuario_id"] = usuario.id
            session["usuario_nombre"] = usuario.nombre
            return redirect("/usuarios/")

        limite_intentos.registrar_fallo("u:" + correo)
        flash("Correo o contraseña incorrectos.", "error")
    avisar_csrf(form)
    return render_template("login/login.html", form=form)


@usuarios.route("/logout")
def logout():
    """Función 2: cierre de sesión."""
    session.clear()
    flash("Sesión cerrada.", "ok")
    return redirect("/usuarios/login")


# ------------------------------------------- Recuperación de contraseña
@usuarios.route("/recuperar", methods=["GET", "POST"])
def recuperar():
    """Función 3, paso 1: genera el código y lo envía por correo."""
    form = RecuperarForm()
    codigo_demo = None
    if form.validate_on_submit():
        correo = form.correo.data.strip().lower()
        usuario = Usuario.query.filter(db.func.lower(Usuario.correo) == correo).first()
        if usuario:
            codigo = generar_codigo(usuario)
            enviado = enviar_codigo(correo, codigo)
            if not enviado and not correo_configurado():
                codigo_demo = codigo   # modo demostración: sin SMTP se muestra en pantalla
        session["recuperar_correo"] = correo
        if codigo_demo is None:
            flash("Si el correo está registrado, recibirás un código de 6 dígitos (caduca en 15 minutos).", "ok")
            return redirect("/usuarios/recuperar/verificar")
    avisar_csrf(form)
    return render_template("recuperacion/solicitar_codigo.html", form=form, codigo_demo=codigo_demo)


@usuarios.route("/recuperar/verificar", methods=["GET", "POST"])
def verificar_codigo():
    """Función 3, paso 2: valida el código y guarda la nueva contraseña."""
    correo = session.get("recuperar_correo")
    if not correo:
        return redirect("/usuarios/recuperar")
    form = VerificarForm()
    if form.validate_on_submit():
        espera = limite_intentos.minutos_restantes("c:" + correo)
        usuario = Usuario.query.filter(db.func.lower(Usuario.correo) == correo).first()
        if espera:
            flash(f"Demasiados intentos. Espera {espera} min.", "error")
        elif usuario and consumir_codigo(usuario, form.codigo.data):
            usuario.contraseña = preparar_clave(form.contrasena.data)
            db.session.commit()
            limite_intentos.limpiar("c:" + correo)
            session.pop("recuperar_correo", None)
            flash("Contraseña actualizada. Ya puedes iniciar sesión.", "ok")
            return redirect("/usuarios/login")
        else:
            limite_intentos.registrar_fallo("c:" + correo)
            flash("Código incorrecto o vencido.", "error")
    avisar_csrf(form)
    return render_template("recuperacion/verificar_codigo.html", form=form)
