"""
Objetivos personales y ejercicios por grupo de edad (Funciones 6 y 7).

Cada objetivo tiene una lista base de ejercicios. Las repeticiones se
ajustan con dos factores: el grupo de edad (7 grupos) y la frecuencia con
que la persona hace ejercicio (baja, media, alta).
"""

OBJETIVOS = {
    "bajar_peso": {
        "nombre": "Bajar de peso",
        "descripcion": "Rutinas con cardio para gastar calorías y mejorar la resistencia.",
        "ejercicios": [("Jumping jacks", 30), ("Sentadillas", 20), ("Mountain climbers", 20),
                       ("Rodillas altas", 30), ("Burpees", 10)],
    },
    "ganar_masa": {
        "nombre": "Ganar masa muscular",
        "descripcion": "Ejercicios de fuerza con el peso del cuerpo para desarrollar músculo.",
        "ejercicios": [("Flexiones", 15), ("Sentadillas", 20), ("Fondos en silla", 12),
                       ("Zancadas", 12), ("Abdominales", 20)],
    },
    "mantenerse_activo": {
        "nombre": "Mantenerse activo",
        "descripcion": "Movimiento ligero y constante para conservar la condición física.",
        "ejercicios": [("Marcha en el lugar", 50), ("Sentadillas", 15), ("Flexiones inclinadas", 10),
                       ("Elevación de talones", 20), ("Estiramientos", 10)],
    },
}

# Los 7 grupos de edad; "factor" reduce o mantiene las repeticiones.
GRUPOS_EDAD = [
    {"clave": "10-14", "min": 10, "max": 14, "factor": 0.6},
    {"clave": "15-19", "min": 15, "max": 19, "factor": 0.9},
    {"clave": "20-29", "min": 20, "max": 29, "factor": 1.0},
    {"clave": "30-39", "min": 30, "max": 39, "factor": 0.9},
    {"clave": "40-49", "min": 40, "max": 49, "factor": 0.8},
    {"clave": "50-59", "min": 50, "max": 59, "factor": 0.65},
    {"clave": "60+",   "min": 60, "max": 120, "factor": 0.5},
]

# Multiplicador según la frecuencia de ejercicio.
FRECUENCIAS = {"baja": 0.8, "media": 1.0, "alta": 1.2}
ETIQUETAS_FRECUENCIA = {
    "baja": "Casi nunca hago ejercicio",
    "media": "A veces (1 a 3 días por semana)",
    "alta": "Con frecuencia (4 días o más)",
}


def opciones_objetivo():
    """Lista [(clave, nombre)] para los selectores de formularios."""
    return [(clave, datos["nombre"]) for clave, datos in OBJETIVOS.items()]


def normalizar_objetivo(valor):
    """Devuelve una clave válida de objetivo; si no coincide usa 'mantenerse_activo'."""
    if valor in OBJETIVOS:
        return valor
    texto = (valor or "").lower()
    if "peso" in texto:
        return "bajar_peso"
    if "masa" in texto or "musc" in texto:
        return "ganar_masa"
    return "mantenerse_activo"


def grupo_de_edad(edad):
    """Devuelve el grupo de edad al que pertenece `edad` (20-29 si no se conoce)."""
    if edad is None:
        edad = 25
    for grupo in GRUPOS_EDAD:
        if grupo["min"] <= edad <= grupo["max"]:
            return grupo
    return GRUPOS_EDAD[0] if edad < 10 else GRUPOS_EDAD[-1]


def ejercicios_para(objetivo, grupo, frecuencia="media"):
    """Lista de ejercicios con repeticiones ajustadas (mínimo 5) para un grupo de edad."""
    clave = normalizar_objetivo(objetivo)
    factor_frecuencia = FRECUENCIAS.get(frecuencia, 1.0)
    resultado = []
    for nombre, base in OBJETIVOS[clave]["ejercicios"]:
        repeticiones = max(5, round(base * grupo["factor"] * factor_frecuencia))
        resultado.append({"nombre": nombre, "repeticiones": repeticiones})
    return resultado


def ejercicios_por_grupos(objetivo, frecuencia="media"):
    """Ejercicios del objetivo organizados por los 7 grupos de edad (Función 6)."""
    return [
        {"grupo": g["clave"], "ejercicios": ejercicios_para(objetivo, g, frecuencia)}
        for g in GRUPOS_EDAD
    ]
