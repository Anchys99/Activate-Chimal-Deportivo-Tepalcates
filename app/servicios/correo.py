"""
Envío de correo por SMTP (Función 3 y mejora futura 2).

Si las variables MAIL_SERVER, MAIL_USERNAME y MAIL_PASSWORD no están
configuradas, la app trabaja en "modo demostración": no envía correos y
muestra el código de recuperación en pantalla.
"""
import smtplib
from email.message import EmailMessage

from flask import current_app


def correo_configurado():
    """True si hay datos suficientes para enviar correo real."""
    cfg = current_app.config
    return bool(cfg.get("MAIL_SERVER") and cfg.get("MAIL_USERNAME") and cfg.get("MAIL_PASSWORD"))


def enviar_codigo(destino, codigo):
    """
    Envía el código de recuperación de 6 dígitos al correo del usuario.
    Devuelve True si se envió, False si falló o no hay correo configurado.
    """
    if not correo_configurado():
        return False

    cfg = current_app.config
    mensaje = EmailMessage()
    mensaje["Subject"] = "Tu código de recuperación · Activate + Chimal"
    mensaje["From"] = cfg.get("MAIL_REMITENTE") or cfg["MAIL_USERNAME"]
    mensaje["To"] = destino
    mensaje.set_content(
        f"Hola.\n\nTu código de verificación es: {codigo}\n"
        f"Caduca en {cfg['CODIGO_RECUPERACION_MINUTOS']} minutos.\n\n"
        "Si no lo solicitaste, ignora este mensaje.\n\nActivate + Chimal · Muévete a tu ritmo"
    )
    try:
        with smtplib.SMTP(cfg["MAIL_SERVER"], cfg["MAIL_PORT"], timeout=15) as servidor:
            servidor.starttls()
            servidor.login(cfg["MAIL_USERNAME"], cfg["MAIL_PASSWORD"])
            servidor.send_message(mensaje)
        return True
    except (smtplib.SMTPException, OSError):
        return False
