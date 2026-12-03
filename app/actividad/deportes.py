"""
Catálogo de deportes, disciplinas y áreas (Funciones 5 y 8).

Las áreas y disciplinas corresponden a la oferta deportiva de la unidad
deportiva comunitaria (IMCUFIDECh, Chimalhuacán) investigada por el equipo.
Los seis deportes principales son los de la lista de funciones del proyecto.
"""

# ---------- Áreas deportivas ----------
AREAS = {
    "atletismo": {
        "nombre": "Atletismo y pista",
        "descripcion": "Pista de tartán para correr o caminar, entrenamiento de atletismo por las tardes "
                       "y escuelas de salto de longitud y altura para niñas, niños y jóvenes.",
        "disciplinas": ["Caminar", "Correr", "Atletismo", "Salto de longitud y altura"],
    },
    "acuaticas": {
        "nombre": "Actividades acuáticas",
        "descripcion": "Clases de natación en alberca semiolímpica (suele aplicarse una cuota de "
                       "recuperación para mantenimiento).",
        "disciplinas": ["Natación"],
    },
    "equipo": {
        "nombre": "Deportes en equipo",
        "descripcion": "Canchas de fútbol (incluye fútbol 5 y cancha profesional), tocho bandera, "
                       "básquetbol en canchas techadas, voleibol y frontón.",
        "disciplinas": ["Fútbol", "Fútbol americano", "Básquetbol", "Voleibol", "Tenis", "Tocho bandera", "Frontón"],
    },
    "combate": {
        "nombre": "Artes marciales y combate",
        "descripcion": "Taekwondo, box, artes marciales mixtas, sanda y wushu.",
        "disciplinas": ["Boxeo", "Taekwondo", "Artes marciales mixtas", "Sanda", "Wushu"],
    },
    "acondicionamiento": {
        "nombre": "Acondicionamiento y recreación",
        "descripcion": "Gimnasia, zumba, alterofilia, área de juegos infantiles y zona de "
                       "patinaje/skateboarding en el parque anexo.",
        "disciplinas": ["Gimnasia", "Zumba", "Alterofilia", "Bicicleta", "Patinaje y skateboarding"],
    },
}

# ---------- Actividades que se pueden registrar (Función 8) ----------
# nombre -> (clave de área, valor MET para estimar calorías)
ACTIVIDADES = {
    "Caminar": ("atletismo", 3.5),
    "Correr": ("atletismo", 8.0),
    "Bicicleta": ("acondicionamiento", 6.0),
    "Fútbol": ("equipo", 7.0),
    "Boxeo": ("combate", 7.0),
    "Natación": ("acuaticas", 6.0),
    "Atletismo": ("atletismo", 7.0),
    "Básquetbol": ("equipo", 6.5),
    "Voleibol": ("equipo", 4.0),
    "Tenis": ("equipo", 7.0),
    "Fútbol americano": ("equipo", 8.0),
    "Taekwondo": ("combate", 6.0),
    "Zumba": ("acondicionamiento", 5.5),
    "Gimnasia": ("acondicionamiento", 4.0),
}


def nombres_actividades():
    """Lista de nombres de actividades para los selectores."""
    return list(ACTIVIDADES)


def area_de(actividad):
    """Devuelve la clave del área de una actividad (o 'acondicionamiento' si no se conoce)."""
    return ACTIVIDADES.get(actividad, ("acondicionamiento", 4.0))[0]


def met_de(actividad):
    """Devuelve el valor MET de una actividad (4.0 por omisión)."""
    return ACTIVIDADES.get(actividad, ("acondicionamiento", 4.0))[1]


# ---------- Los seis deportes de la lista de funciones (Función 5) ----------
DEPORTES = {
    "futbol": {
        "nombre": "Fútbol", "area": "equipo", "duracion": "60 a 90 minutos",
        "descripcion": "Deporte de equipo que se juega con los pies. Combina resistencia, velocidad y coordinación.",
        "beneficios": ["Mejora la resistencia cardiovascular", "Fortalece las piernas", "Fomenta el trabajo en equipo"],
    },
    "basquetbol": {
        "nombre": "Básquetbol", "area": "equipo", "duracion": "40 a 60 minutos",
        "descripcion": "Dos equipos buscan encestar el balón en el aro rival. Exige saltos, carreras cortas y puntería.",
        "beneficios": ["Mejora la coordinación", "Aumenta la agilidad", "Trabaja piernas y brazos"],
    },
    "tenis": {
        "nombre": "Tenis", "area": "equipo", "duracion": "45 a 60 minutos",
        "descripcion": "Se juega con raqueta, de forma individual o en parejas. Desarrolla reflejos y concentración.",
        "beneficios": ["Mejora los reflejos", "Fortalece brazos y abdomen", "Desarrolla la concentración"],
    },
    "natacion": {
        "nombre": "Natación", "area": "acuaticas", "duracion": "30 a 45 minutos",
        "descripcion": "Ejercicio completo de bajo impacto que trabaja todo el cuerpo y cuida las articulaciones.",
        "beneficios": ["Bajo impacto en articulaciones", "Mejora la capacidad pulmonar", "Trabaja todo el cuerpo"],
    },
    "voleibol": {
        "nombre": "Voleibol", "area": "equipo", "duracion": "45 a 60 minutos",
        "descripcion": "Dos equipos separados por una red buscan que el balón toque el suelo rival. Requiere saltos y comunicación.",
        "beneficios": ["Mejora la potencia de salto", "Fortalece hombros y brazos", "Fomenta la comunicación"],
    },
    "futbol_americano": {
        "nombre": "Fútbol americano", "area": "equipo", "duracion": "60 a 90 minutos",
        "descripcion": "Deporte de equipo con jugadas estratégicas, mucha fuerza y explosividad. Su versión recreativa sin contacto es el tocho bandera.",
        "beneficios": ["Desarrolla fuerza y potencia", "Mejora la velocidad", "Fomenta la estrategia"],
    },
}


def listar_deportes():
    """Devuelve [(clave, nombre)] de los seis deportes principales."""
    return [(clave, datos["nombre"]) for clave, datos in DEPORTES.items()]


def obtener_deporte(clave):
    """Devuelve los datos de un deporte o None si no existe."""
    return DEPORTES.get(clave)
