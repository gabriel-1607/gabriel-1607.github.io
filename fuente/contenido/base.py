# -*- coding: utf-8 -*-
"""Datos generales del sitio, textos de la interfaz y mapa de rutas.

Cada texto va en los tres idiomas con t(es, en, fr). Para añadir algo nuevo,
copia una entrada parecida y cambia el contenido; luego ejecuta
`python3 fuente/construir.py` desde la raíz del repositorio.
"""


def t(es, en=None, fr=None):
    """Texto en tres idiomas. Si falta un idioma, se usa el español."""
    return {"es": es, "en": en if en is not None else es, "fr": fr if fr is not None else es}


LANGS = ["es", "en", "fr"]
LANG_NAMES = {"es": "Español", "en": "English", "fr": "Français"}
LOCALE = {"es": "es_EC", "en": "en_US", "fr": "fr_FR"}
BASE_URL = "https://gabriel-1607.github.io/"
UPDATED = "2026-12-09"

PERSONA = {
    "nombre": "Gabriel Ambrosini Cabrera",
    "nombre_completo": "Gabriel Enrique Ambrosini Cabrera",
    "correo": "gabrielambrosini02@gmail.com",
    "whatsapp": "+593 98 404 8732",
    "whatsapp_url": "https://wa.me/593984048732",
    "linkedin": "https://www.linkedin.com/in/gabrielambrosini",
    "github": "https://github.com/gabriel-1607",
    "web": "https://gabriel-1607.github.io/",
    "ciudad": t("Guayaquil, Ecuador", "Guayaquil, Ecuador", "Guayaquil, Équateur"),
    "titular": t(
        "Profesor de latín y humanidades · Ingeniero full-stack (Django) · Redes e infraestructura de TI",
        "Latin and humanities teacher · Full-cycle, full-stack engineer (Django) · Network and IT infrastructure",
        "Professeur de latin et de lettres classiques · Ingénieur full-stack (Django) · Réseaux et infrastructure informatique",
    ),
    "nacionalidad": t(
        "Ecuatoriana e italiana (ciudadano de la Unión Europea)",
        "Ecuadorian and Italian (European Union citizen)",
        "Équatorienne et italienne (citoyen de l’Union européenne)",
    ),
}

# Tipos de página: resumen (concisa), panorama (masiva) y ficha (detalle).
PTYPES = {
    "resumen": t("Resumen", "Overview", "Aperçu"),
    "panorama": t("Panorama completo", "Full picture", "Vue complète"),
    "ficha": t("Ficha de detalle", "Detail page", "Fiche détaillée"),
}
PTYPE_HELP = {
    "resumen": t(
        "Lo esencial en pocos minutos: quién soy, qué hago y por dónde seguir.",
        "The essentials in a few minutes: who I am, what I do and where to go next.",
        "L’essentiel en quelques minutes : qui je suis, ce que je fais et où continuer.",
    ),
    "panorama": t(
        "Todo un tema en una sola página, con todos los datos, ordenado en desplegables, pestañas y filtros.",
        "A whole topic on one page, with every fact, organized in accordions, tabs and filters.",
        "Tout un sujet sur une seule page, avec toutes les données, organisé en accordéons, onglets et filtres.",
    ),
    "ficha": t(
        "Un solo elemento (un puesto, un proyecto, un curso, un idioma) contado con todo el detalle que tengo.",
        "A single item (a job, a project, a course, a language) described in all the detail I have.",
        "Un seul élément (un poste, un projet, une formation, une langue) décrit avec tout le détail dont je dispose.",
    ),
}

# Rutas de las páginas principales: clave -> (es, en, fr), tipo, título, descripción
PAGES = {
    "inicio": {
        "path": t("", "en/", "fr/"), "type": "resumen",
        "title": t("Gabriel Ambrosini Cabrera", "Gabriel Ambrosini Cabrera", "Gabriel Ambrosini Cabrera"),
        "nav": t("Inicio", "Home", "Accueil"),
        "desc": t(
            "Profesor de latín y humanidades, ingeniero full-stack (Django) y técnico de redes e infraestructura de TI en Guayaquil, Ecuador.",
            "Latin and humanities teacher, full-cycle full-stack engineer (Django) and network and IT infrastructure technician in Guayaquil, Ecuador.",
            "Professeur de latin et de lettres classiques, ingénieur full-stack (Django) et technicien réseaux et infrastructure informatique à Guayaquil, en Équateur.",
        ),
    },
    "docencia": {
        "path": t("docencia/", "en/teaching/", "fr/enseignement/"), "type": "resumen",
        "title": t("Docencia", "Teaching", "Enseignement"), "nav": t("Docencia", "Teaching", "Enseignement"),
        "desc": t(
            "Mi perfil como profesor: latín, griego antiguo, filosofía y tutoría académica de niños y adolescentes.",
            "My profile as a teacher: Latin, Ancient Greek, philosophy and academic tutoring for children and teenagers.",
            "Mon profil d’enseignant : latin, grec ancien, philosophie et tutorat scolaire pour enfants et adolescents.",
        ),
    },
    "tecnologia": {
        "path": t("tecnologia/", "en/technology/", "fr/technologie/"), "type": "resumen",
        "title": t("Tecnología", "Technology", "Technologie"), "nav": t("Tecnología", "Technology", "Technologie"),
        "desc": t(
            "Mi perfil técnico: aplicaciones web con Django y JavaScript, bases de datos, redes, servidores y soporte de TI.",
            "My technical profile: web apps with Django and JavaScript, databases, networks, servers and IT support.",
            "Mon profil technique : applications web avec Django et JavaScript, bases de données, réseaux, serveurs et support informatique.",
        ),
    },
    "trayectoria": {
        "path": t("trayectoria/", "en/experience/", "fr/parcours/"), "type": "panorama",
        "title": t("Trayectoria", "Experience", "Parcours"), "nav": t("Trayectoria", "Experience", "Parcours"),
        "desc": t(
            "Todos mis puestos, de docencia y de tecnología, con funciones, resultados, herramientas y fechas.",
            "All my jobs, in teaching and in technology, with duties, results, tools and dates.",
            "Tous mes postes, dans l’enseignement et la technologie, avec missions, résultats, outils et dates.",
        ),
    },
    "formacion": {
        "path": t("formacion/", "en/education/", "fr/formation/"), "type": "panorama",
        "title": t("Formación", "Education", "Formation"), "nav": t("Formación", "Education", "Formation"),
        "desc": t(
            "Estudios universitarios, certificados de Harvard, formación filosófica y doctrinal, y lecturas en curso.",
            "University studies, Harvard certificates, philosophical and doctrinal formation, and current reading.",
            "Études universitaires, certificats de Harvard, formation philosophique et doctrinale, et lectures en cours.",
        ),
    },
    "proyectos": {
        "path": t("proyectos/", "en/projects/", "fr/projets/"), "type": "panorama",
        "title": t("Proyectos", "Projects", "Projets"), "nav": t("Proyectos", "Projects", "Projets"),
        "desc": t(
            "Aplicaciones, herramientas de infraestructura, contribuciones de código abierto y sitios web, con buscador y filtros.",
            "Applications, infrastructure tools, open-source contributions and websites, with search and filters.",
            "Applications, outils d’infrastructure, contributions open source et sites web, avec recherche et filtres.",
        ),
    },
    "habilidades": {
        "path": t("habilidades/", "en/skills/", "fr/competences/"), "type": "panorama",
        "title": t("Habilidades", "Skills", "Compétences"), "nav": t("Habilidades", "Skills", "Compétences"),
        "desc": t(
            "El árbol completo de lo que sé hacer, en tecnología y en docencia, y dónde lo he usado.",
            "The full tree of what I can do, in technology and in teaching, and where I have used it.",
            "L’arbre complet de ce que je sais faire, en technologie et en enseignement, et où je l’ai utilisé.",
        ),
    },
    "idiomas": {
        "path": t("idiomas/", "en/languages/", "fr/langues/"), "type": "panorama",
        "title": t("Idiomas", "Languages", "Langues"), "nav": t("Idiomas", "Languages", "Langues"),
        "desc": t(
            "Seis lenguas: español, inglés, francés, latín, griego antiguo e italiano, con nivel y pruebas de cada una.",
            "Six languages: Spanish, English, French, Latin, Ancient Greek and Italian, with the level and evidence for each.",
            "Six langues : espagnol, anglais, français, latin, grec ancien et italien, avec le niveau et les preuves de chacune.",
        ),
    },
    "cronologia": {
        "path": t("cronologia/", "en/timeline/", "fr/chronologie/"), "type": "panorama",
        "title": t("Cronología", "Timeline", "Chronologie"), "nav": t("Cronología", "Timeline", "Chronologie"),
        "desc": t(
            "Todo lo que he hecho, de 2013 a hoy, en orden de fechas.",
            "Everything I have done, from 2013 to today, in date order.",
            "Tout ce que j’ai fait, de 2013 à aujourd’hui, par ordre chronologique.",
        ),
    },
    "ficha": {
        "path": t("ficha/", "en/fact-sheet/", "fr/fiche/"), "type": "panorama",
        "title": t("Ficha de datos", "Fact sheet", "Fiche de données"), "nav": t("Ficha de datos", "Fact sheet", "Fiche de données"),
        "desc": t(
            "Todos mis datos en tablas: contacto, fechas exactas, cifras con su fuente, credenciales y enlaces.",
            "All my data in tables: contact, exact dates, figures with their source, credentials and links.",
            "Toutes mes données en tableaux : contact, dates exactes, chiffres avec leur source, identifiants et liens.",
        ),
    },
    "servicios": {
        "path": t("servicios/", "en/services/", "fr/services/"), "type": "resumen",
        "title": t("Servicios", "Services", "Services"), "nav": t("Servicios", "Services", "Services"),
        "desc": t(
            "En qué puedo ayudarte: aplicaciones web, páginas web, clases de latín y soporte de TI, con preguntas frecuentes.",
            "How I can help: web applications, websites, Latin lessons and IT support, with frequently asked questions.",
            "Comment je peux vous aider : applications web, sites web, cours de latin et support informatique, avec une FAQ.",
        ),
    },
    "cv": {
        "path": t("cv/", "en/cv/", "fr/cv/"), "type": "resumen",
        "title": t("Currículum", "Résumé", "CV"), "nav": t("Currículum", "Résumé", "CV"),
        "desc": t(
            "Mi currículum en una página, en versión docente y en versión técnica, listo para imprimir.",
            "My résumé on one page, in a teaching version and a technical version, ready to print.",
            "Mon CV sur une page, en version enseignement et en version technique, prêt à imprimer.",
        ),
    },
    "contacto": {
        "path": t("contacto/", "en/contact/", "fr/contact/"), "type": "resumen",
        "title": t("Contacto", "Contact", "Contact"), "nav": t("Contacto", "Contact", "Contact"),
        "desc": t(
            "Correo, WhatsApp, LinkedIn y GitHub.",
            "Email, WhatsApp, LinkedIn and GitHub.",
            "E-mail, WhatsApp, LinkedIn et GitHub.",
        ),
    },
    "buscar": {
        "path": t("buscar/", "en/search/", "fr/recherche/"), "type": "resumen",
        "title": t("Buscar en el sitio", "Search the site", "Rechercher sur le site"), "nav": t("Buscar", "Search", "Rechercher"),
        "desc": t(
            "Busca cualquier dato del sitio: un proyecto, una tecnología, una fecha o un autor.",
            "Search any fact on the site: a project, a technology, a date or an author.",
            "Cherchez n’importe quelle donnée du site : un projet, une technologie, une date ou un auteur.",
        ),
    },
    "mapa": {
        "path": t("mapa-del-sitio/", "en/site-map/", "fr/plan-du-site/"), "type": "resumen",
        "title": t("Mapa del sitio", "Site map", "Plan du site"), "nav": t("Mapa del sitio", "Site map", "Plan du site"),
        "desc": t(
            "Todas las páginas del sitio, agrupadas por tipo: resúmenes, panoramas completos y fichas de detalle.",
            "Every page on the site, grouped by type: overviews, full pictures and detail pages.",
            "Toutes les pages du site, regroupées par type : aperçus, vues complètes et fiches détaillées.",
        ),
    },
}

NAV_MAIN = ["docencia", "tecnologia", "trayectoria", "formacion", "proyectos"]
NAV_MORE = ["habilidades", "idiomas", "cronologia", "ficha", "servicios", "cv", "contacto", "mapa"]

UI = {
    "skip": t("Saltar al contenido", "Skip to content", "Aller au contenu"),
    "menu": t("Menú", "Menu", "Menu"),
    "more": t("Más", "More", "Plus"),
    "theme": t("Cambiar entre modo claro y oscuro", "Switch between light and dark mode", "Basculer entre mode clair et sombre"),
    "search": t("Buscar", "Search", "Rechercher"),
    "lang_label": t("Idioma", "Language", "Langue"),
    "brand_sub": t("Docencia · Tecnología", "Teaching · Technology", "Enseignement · Technologie"),
    "home": t("Inicio", "Home", "Accueil"),
    "updated": t("Actualizado el 9 de diciembre de 2026", "Updated on 9 December 2026", "Mis à jour le 9 décembre 2026"),
    "present": t("actualidad", "present", "aujourd’hui"),
    "on_this_page": t("En esta página", "On this page", "Sur cette page"),
    "open_all": t("Abrir todo", "Expand all", "Tout ouvrir"),
    "close_all": t("Cerrar todo", "Collapse all", "Tout fermer"),
    "see_detail": t("Ver la ficha completa", "See the full page", "Voir la fiche complète"),
    "see_all": t("Ver todo", "See all", "Tout voir"),
    "all": t("Todos", "All", "Tous"),
    "filter_text": t("Filtrar por texto", "Filter by text", "Filtrer par texte"),
    "no_results": t("No hay resultados con ese filtro. Prueba con otra palabra o quita algún filtro.",
                    "No results with that filter. Try another word or remove a filter.",
                    "Aucun résultat avec ce filtre. Essayez un autre mot ou retirez un filtre."),
    "prev": t("Anterior", "Previous", "Précédent"),
    "next": t("Siguiente", "Next", "Suivant"),
    "slide": t("Elemento", "Item", "Élément"),
    "results": t("resultados", "results", "résultats"),
    "search_error": t("No se pudo cargar el índice de búsqueda.", "The search index could not be loaded.", "L’index de recherche n’a pas pu être chargé."),
    "copied": t("Copiado", "Copied", "Copié"),
    "copy": t("Copiar", "Copy", "Copier"),
    "to_top": t("Volver arriba", "Back to top", "Retour en haut"),
    "role": t("Puesto", "Role", "Poste"),
    "org": t("Organización", "Organization", "Organisation"),
    "place": t("Lugar", "Location", "Lieu"),
    "mode": t("Modalidad", "Work mode", "Modalité"),
    "dates": t("Fechas", "Dates", "Dates"),
    "duration": t("Duración", "Duration", "Durée"),
    "status": t("Estado", "Status", "Statut"),
    "stack": t("Tecnologías", "Stack", "Technologies"),
    "tools": t("Herramientas", "Tools", "Outils"),
    "links": t("Enlaces", "Links", "Liens"),
    "results_h": t("Resultados", "Results", "Résultats"),
    "context": t("Contexto", "Context", "Contexte"),
    "what_i_did": t("Qué hice", "What I did", "Ce que j’ai fait"),
    "related": t("Relacionado", "Related", "Liés"),
    "related_projects": t("Proyectos relacionados", "Related projects", "Projets liés"),
    "where_used": t("Dónde lo usé", "Where I used it", "Où je l’ai utilisé"),
    "before": t("Antes", "Before", "Avant"),
    "after": t("Después", "After", "Après"),
    "source": t("Fuente", "Source", "Source"),
    "figure": t("Cifra", "Figure", "Chiffre"),
    "what": t("Qué", "What", "Quoi"),
    "level": t("Nivel", "Level", "Niveau"),
    "evidence": t("Pruebas y uso", "Evidence and use", "Preuves et usage"),
    "listening": t("Comprensión auditiva", "Listening", "Compréhension orale"),
    "speaking": t("Expresión oral", "Speaking", "Expression orale"),
    "reading": t("Lectura", "Reading", "Lecture"),
    "writing": t("Escritura", "Writing", "Écriture"),
    "teaching": t("Docencia", "Teaching", "Enseignement"),
    "technology": t("Tecnología", "Technology", "Technologie"),
    "humanities": t("Humanidades", "Humanities", "Humanités"),
    "education": t("Formación", "Education", "Formation"),
    "private": t("Proyecto interno de la empresa: sin código público.", "Internal company project: no public code.", "Projet interne de l’entreprise : pas de code public."),
    "pending": t("Pendiente de completar", "To be completed", "À compléter"),
    "credential": t("Credencial", "Credential", "Identifiant"),
    "institution": t("Institución", "Institution", "Établissement"),
    "program": t("Programa", "Program", "Programme"),
    "in_progress": t("en curso", "in progress", "en cours"),
    "done": t("terminado", "completed", "terminé"),
    "print": t("Imprimir", "Print", "Imprimer"),
    "json": t("Datos en JSON", "Data as JSON", "Données en JSON"),
    "footer_site": t("Sitio", "Site", "Site"),
    "footer_profile": t("Perfil", "Profile", "Profil"),
    "footer_contact": t("Contacto", "Contact", "Contact"),
    "footer_data": t("Datos", "Data", "Données"),
    "colophon": t(
        "Sitio estático, sin cookies ni rastreadores. Todos los datos están también en un archivo JSON.",
        "Static site, no cookies or trackers. All the data is also available as a JSON file.",
        "Site statique, sans cookies ni traceurs. Toutes les données sont aussi disponibles dans un fichier JSON.",
    ),
    "page_type": t("Tipo de página", "Page type", "Type de page"),
    "kind_exp": t("Puesto", "Job", "Poste"),
    "kind_edu": t("Formación", "Education", "Formation"),
    "kind_proj": t("Proyecto", "Project", "Projet"),
    "kind_skill": t("Habilidad", "Skill", "Compétence"),
    "kind_lang": t("Idioma", "Language", "Langue"),
    "kind_page": t("Página", "Page", "Page"),
    "search_ph": t("Escribe: Django, Summa, VLAN, 2024, Gilson…", "Type: Django, Summa, VLAN, 2024, Gilson…", "Tapez : Django, Summa, VLAN, 2024, Gilson…"),
    "email": t("Correo", "Email", "E-mail"),
    "write_me": t("Escríbeme", "Write to me", "Écrivez-moi"),
    "years": t("años", "years", "ans"),
    "months": t("meses", "months", "mois"),
    "month": t("mes", "month", "mois"),
    "year": t("año", "year", "an"),
}

MONTHS = {
    "es": ["ene.", "feb.", "mar.", "abr.", "may.", "jun.", "jul.", "ago.", "sep.", "oct.", "nov.", "dic."],
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."],
}
