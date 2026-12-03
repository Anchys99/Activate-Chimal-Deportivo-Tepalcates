"""
Fuentes bibliográficas (formato APA 7) y cita introductoria.

Todas las fuentes 1 a 5 son documentos o páginas oficiales del Gobierno de
México (Secretaría de Salud y sus órganos sectorizados). El contenido de la
aplicación está parafraseado; solo la cita introductoria es textual y breve.
"""

FUENTES = [
    {
        "id": 1,
        "apa": "Secretaría de Salud, Comisión Nacional contra las Adicciones. (2022). "
               "Conoce sobre las drogas y algo más… Guía preventiva para adolescentes (3.ª ed.). Gobierno de México.",
        "url": "https://www.gob.mx/cms/uploads/attachment/file/880016/Guia_Drogas_2022_web.pdf",
    },
    {
        "id": 2,
        "apa": "Secretaría de Salud. (2023). Día Mundial de la Actividad Física, 6 de abril: ¡Actívate por tu salud! "
               "[Infografía]. Gobierno de México.",
        "url": "https://www.gob.mx/cms/uploads/attachment/file/815011/ACTIVIDAD_FISICA_2023.pdf",
    },
    {
        "id": 3,
        "apa": "Secretaría de Salud. (s. f.). Physical activity and sport influence in your mental health [Artículo]. "
               "Gobierno de México.",
        "url": "https://www.gob.mx/salud/en/articulos/physical-activity-and-sport-influence-in-your-mental-health",
    },
    {
        "id": 4,
        "apa": "Secretaría de Salud, Comisión Nacional contra las Adicciones. (s. f.). Hablemos sobre alcohol, tabaco "
               "y otras drogas [Material para padres y madres de familia]. Gobierno de México.",
        "url": "https://www.gob.mx/cms/uploads/attachment/file/819592/Padres-y-madres-de-familia-alcohol.pdf",
    },
    {
        "id": 5,
        "apa": "Centros de Integración Juvenil. (2022). Presentación institucional 2022. Gobierno de México.",
        "url": "https://www.gob.mx/cms/uploads/attachment/file/894040/Presentaci_n_institucional_2022_160323.pdf",
    },
    {
        "id": 6,
        "apa": "Equipo Activate + Chimal. (2026). Oferta deportiva de la unidad deportiva IMCUFIDECh "
               "[Investigación en línea del equipo; no es documento de la Secretaría de Salud].",
        "url": "",
    },
    {
        "id": 7,
        "apa": "Secretaría de Salud, Dirección General de Promoción de la Salud. (2023). Guías alimentarias saludables "
               "y sostenibles para la población mexicana: Plato del Bien Comer [Infografía]. Gobierno de México.",
        "url": "https://www.gob.mx/cms/uploads/attachment/file/863929/Infografi_a_Gui_as_Alimentarias_Poblacio_n_16Oct23.pdf",
    },
    {
        "id": 8,
        "apa": "Instituto Mexicano del Seguro Social. (s. f.). Características de una alimentación correcta "
               "[Infografía NutrIMSS]. Gobierno de México.",
        "url": "https://www.imss.gob.mx/sites/all/statics/salud/infografias/alimentacion-saludable/Caracteristicas-alimentacion-correcta.pdf",
    },
    {
        "id": 9,
        "apa": "Instituto Mexicano del Seguro Social. (s. f.). Higiene del sueño [Infografía]. Gobierno de México.",
        "url": "https://www.imss.gob.mx/sites/all/statics/salud/infografiasl/Higiene-sueno.pdf",
    },
    {
        "id": 10,
        "apa": "Instituto Mexicano del Seguro Social. (2024, 16 de abril). Para atender problemas del sueño, IMSS recomienda "
               "establecer horarios regulares para dormir, levantarse y evitar consumo de bebidas energizantes "
               "[Boletín de prensa]. Gobierno de México.",
        "url": "https://www.imss.gob.mx/sites/all/statics/i2f_news/IMSS%20Bolet%C3%ADn%20181.pdf",
    },
]

# Cita introductoria (Guía de observación, indicador 2). Fuente 1, introducción de la guía.
CITA = {
    "texto": "La adolescencia es como subirte a una montaña rusa: acomódate, protégete y aprende a disfrutarla.",
    "autor": "Secretaría de Salud – Comisión Nacional contra las Adicciones",
    "fuente": 1,
}


def fuentes_por_ids(ids):
    """Devuelve solo las fuentes indicadas (cada página muestra únicamente las que usa)."""
    return [f for f in FUENTES if f["id"] in ids]
