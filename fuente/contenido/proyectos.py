# -*- coding: utf-8 -*-
"""Proyectos: aplicaciones, infraestructura, código abierto y sitios web.

Campos: slug, name, cat ("web", "infra", "oss", "doc", "curso"), status ("on" en uso o publicado,
"wip" en curso, "done" terminado), start, end, private (sin código público), summary,
context, sections [{title, items}], stack, figures, links [(etiqueta, url)], note, exp, edu.
"""
from .base import t

CATS = {
    "web": t("Aplicaciones web", "Web applications", "Applications web"),
    "infra": t("Infraestructura y TI", "Infrastructure and IT", "Infrastructure et informatique"),
    "oss": t("Código abierto", "Open source", "Open source"),
    "doc": t("Docencia y sitios", "Teaching and websites", "Enseignement et sites"),
    "curso": t("Ejercicios de cursos", "Course work", "Travaux de cours"),
}
STATUS = {
    "on": t("En uso", "In use", "En service"),
    "wip": t("En desarrollo", "In development", "En développement"),
    "done": t("Terminado", "Completed", "Terminé"),
    "review": t("En revisión", "In review", "En relecture"),
}

PROYECTOS = [
    # ------------------------------------------------------------------ SEP
    {
        "slug": "sep", "name": t("SEP · Stakeholder Engagement Platform"), "cat": "web", "status": "wip",
        "start": "2025-07", "end": None, "private": False, "exp": None, "edu": "harvard",
        "summary": t(
            "Plataforma en Django para que una comunidad decida en tres pasos: los miembros proponen temas, los temas con apoyo suficiente pasan a debate y los comentarios más apoyados dan lugar a encuestas.",
            "A Django platform where a community decides in three steps: members propose topics, topics with enough support become debates, and the most supported comments lead to polls.",
            "Une plateforme Django où une communauté décide en trois étapes : les membres proposent des sujets, les sujets assez soutenus deviennent des débats et les commentaires les plus soutenus mènent à des sondages.",
        ),
        "context": t(
            "Vivo en una urbanización con administración elegida por los vecinos. En las reuniones la gente opina, pero lo que dice no queda registrado ni se discute a fondo, y los administradores deciden casi solos. SEP nació de esas reuniones y de una conversación con mi padre sobre las fases de la investigación de mercados: sondeo, grupos focales y encuestas. Es mi proyecto final de CS50W.",
            "I live in a housing development run by managers elected by the residents. At meetings people give their opinion, but what they say is not recorded or discussed in depth, and the managers end up deciding almost alone. SEP came out of those meetings and out of a conversation with my father about the phases of market research: polls, focus groups and surveys. It is my CS50W final project.",
            "J’habite une résidence gérée par des administrateurs élus par les habitants. En réunion, chacun donne son avis, mais rien n’est consigné ni discuté à fond, et les administrateurs finissent par décider presque seuls. SEP est né de ces réunions et d’une conversation avec mon père sur les étapes d’une étude de marché : sondage, groupes de discussion et enquêtes. C’est mon projet final de CS50W.",
        ),
        "sections": [
            {"title": t("Cómo funciona", "How it works", "Fonctionnement"), "items": [
                t("Temas: cada persona propone un solo tema, con título y descripción de largo limitado. Los demás lo apoyan o lo rechazan.", "Topics: each person proposes a single topic, with a title and a description of limited length. Others support or reject it.", "Sujets : chaque personne propose un seul sujet, avec un titre et une description de longueur limitée. Les autres le soutiennent ou le rejettent."),
                t("Debates: cuando la diferencia entre apoyos y rechazos supera la mitad de los miembros, el tema pasa a debate. Cada persona deja un solo comentario, que también se apoya o se rechaza.", "Debates: when the difference between supports and rejections passes half of the members, the topic becomes a debate. Each person leaves a single comment, which can also be supported or rejected.", "Débats : quand l’écart entre soutiens et rejets dépasse la moitié des membres, le sujet devient un débat. Chacun laisse un seul commentaire, qui peut aussi être soutenu ou rejeté."),
                t("Encuestas: el comentario que alcanza mayoría pasa, con el debate, al responsable, que prepara una encuesta cerrada de sí o no o de opción múltiple.", "Polls: the comment that reaches a majority goes, with the debate, to the person in charge, who prepares a closed poll (yes/no or multiple choice).", "Sondages : le commentaire qui obtient la majorité est transmis, avec le débat, au responsable, qui prépare un sondage fermé (oui/non ou choix multiple)."),
            ]},
            {"title": t("Lo técnico", "Under the hood", "Côté technique"), "items": [
                t("Backend en Django con siete modelos, restricciones en la clase Meta y serialización en varias capas.", "Django back end with seven models, constraints in the Meta class and multi-layer serialization.", "Back-end Django avec sept modèles, contraintes dans la classe Meta et sérialisation sur plusieurs niveaux."),
                t("Frontend en JavaScript sin frameworks: Fetch API, JSON, manipulación del DOM y plantillas HTML anidadas.", "Framework-free JavaScript front end: Fetch API, JSON, DOM manipulation and nested HTML templates.", "Front-end en JavaScript sans framework : Fetch API, JSON, manipulation du DOM et gabarits HTML imbriqués."),
                t("Dos sistemas de voto: apoyo o rechazo (uno anula al otro, con actualización visual inmediata y manejo de fallos de conexión) y encuestas con preguntas de opción única o múltiple.", "Two voting systems: support or reject (one cancels the other, with immediate visual updates and handling of connection failures) and polls with single- or multiple-choice questions.", "Deux systèmes de vote : soutien ou rejet (l’un annule l’autre, avec mise à jour visuelle immédiate et gestion des échecs de connexion) et sondages à choix unique ou multiple."),
                t("El framework de mensajes de Django conectado a las respuestas AJAX, con avisos de Bootstrap y una clase de JavaScript que valida, limita y pone en cola los mensajes.", "Django’s messages framework connected to the AJAX responses, with Bootstrap toasts and a JavaScript class that validates, rate-limits and queues messages.", "Le framework de messages de Django relié aux réponses AJAX, avec des notifications Bootstrap et une classe JavaScript qui valide, limite et met en file les messages."),
                t("Clases de error propias en Python y en JavaScript para separar los errores esperados de los inesperados.", "Custom error classes in Python and JavaScript to tell expected errors from unexpected ones.", "Classes d’erreur personnalisées en Python et en JavaScript pour distinguer les erreurs attendues des inattendues."),
                t("Formulario de administración que añade opciones a cada pregunta de forma dinámica, sin límite.", "An admin form that adds options to each question dynamically, with no limit.", "Un formulaire d’administration qui ajoute des options à chaque question de façon dynamique, sans limite."),
                t("Pruebas con unittest y Selenium. Despliegue en Railway con PostgreSQL, configurado con variables de entorno.", "Tests with unittest and Selenium. Deployed on Railway with PostgreSQL, configured through environment variables.", "Tests avec unittest et Selenium. Déployée sur Railway avec PostgreSQL, configurée par variables d’environnement."),
            ]},
            {"title": t("Estado y próximos pasos", "Status and next steps", "État et prochaines étapes"), "items": [
                t("Probada con más de 10 usuarios. Aún no está en producción: la preparo para una comunidad de unas 200 personas.", "Tested with 10+ users. Not in production yet: I am preparing it for a community of about 200 people.", "Testée avec plus de 10 utilisateurs. Pas encore en production : je la prépare pour une communauté d’environ 200 personnes."),
                t("Siguiente trabajo: direcciones propias para cada sección (enlaces directos), con un módulo pequeño de JavaScript hecho por mí en lugar de adoptar un framework.", "Next: a direct URL for every section (deep links), with a small JavaScript module of my own instead of adopting a framework.", "Prochaine étape : une URL propre à chaque section (liens directs), avec un petit module JavaScript personnel plutôt qu’un framework."),
            ]},
        ],
        "stack": ["Python", "Django", "JavaScript", "PostgreSQL", "Bootstrap", "unittest", "Selenium", "Railway", "Git"],
        "figures": [("7", t("modelos de datos", "data models", "modèles de données")), ("10+", t("usuarios de prueba", "test users", "utilisateurs de test")), ("3", t("fases de decisión", "decision phases", "phases de décision"))],
        "links": [
            (t("Demo en vivo", "Live demo", "Démo en ligne"), "https://sep-production-2ec0.up.railway.app"),
            (t("Código en GitHub", "Code on GitHub", "Code sur GitHub"), "https://github.com/gabriel-1607/SEP"),
            (t("Vídeo de demostración", "Demo video", "Vidéo de démonstration"), "https://youtu.be/JviAjaD_f8M"),
        ],
    },
    # ------------------------------------------------------------------ Inventario
    {
        "slug": "inventario", "name": t("Inventario de TI y actas de entrega", "IT inventory and handover forms", "Inventaire informatique et procès-verbaux de remise"),
        "cat": "web", "status": "on", "start": "2026-06", "end": "2026-12", "private": True, "exp": "eq-soluciones", "edu": None,
        "summary": t(
            "La primera aplicación de inventario de TI de Lukmar: 228 equipos con custodio, estado e historial, actas de entrega generadas solas, fotos y exportación a Excel.",
            "Lukmar’s first IT inventory app: 228 assets with custodian, status and history, handover forms generated automatically, photos and Excel export.",
            "La première application d’inventaire informatique de Lukmar : 228 équipements avec détenteur, état et historique, procès-verbaux générés automatiquement, photos et export Excel.",
        ),
        "context": t(
            "La empresa no tenía inventario de sus equipos. Cada acta de entrega se llenaba a mano y tardaba unos 10 minutos. Empecé con una aplicación de una sola página guardada en el navegador y la pasé después a Supabase.",
            "The company had no inventory of its equipment. Each handover form was filled in by hand and took about 10 minutes. I started with a single-page app stored in the browser and later moved it to Supabase.",
            "L’entreprise n’avait aucun inventaire de ses équipements. Chaque procès-verbal se remplissait à la main et prenait une dizaine de minutes. J’ai commencé par une application monopage stockée dans le navigateur, puis je l’ai migrée vers Supabase.",
        ),
        "sections": [
            {"title": t("Funciones", "Features", "Fonctionnalités"), "items": [
                t("Registro de cada equipo con custodio, estado, propiedad y tipo; cada equipo tiene siempre un custodio y el estado es un dato aparte.", "A record for each asset with custodian, status, ownership and type; every asset always has a custodian, and status is a separate field.", "Une fiche par équipement avec détenteur, état, propriété et type ; chaque équipement a toujours un détenteur, et l’état est une donnée séparée."),
                t("Historial de custodios por tramos, con fecha de entrega y de devolución; el filtro por custodio busca también en los custodios anteriores.", "Custodian history by periods, with handover and return dates; the custodian filter also searches previous custodians.", "Historique des détenteurs par périodes, avec dates de remise et de restitution ; le filtre par détenteur cherche aussi parmi les anciens détenteurs."),
                t("Actas de entrega y devolución generadas desde la aplicación con el formulario oficial de la empresa: hasta seis equipos por acta y un custodio por acta.", "Handover and return forms generated from the app on the company’s official template: up to six assets and one custodian per form.", "Procès-verbaux de remise et de restitution générés depuis l’application sur le modèle officiel de l’entreprise : jusqu’à six équipements et un détenteur par document."),
                t("Sección de actas pendientes de firma.", "A section for forms still awaiting signature.", "Une section pour les procès-verbaux en attente de signature."),
                t("Fotos de los equipos, reducidas en el navegador antes de subirlas.", "Asset photos, resized in the browser before upload.", "Photos des équipements, réduites dans le navigateur avant l’envoi."),
                t("Exportación a Excel sobre una plantilla real con tablas de Excel.", "Excel export onto a real template with Excel tables.", "Export Excel sur un vrai modèle avec des tableaux Excel."),
                t("Tipos, propiedades y estados configurables desde la propia aplicación, solo por el administrador.", "Types, ownership values and statuses configurable from the app itself, by the administrator only.", "Types, propriétés et états configurables depuis l’application, par l’administrateur uniquement."),
                t("Avisos y confirmaciones propios en lugar de las ventanas del navegador.", "Custom notifications and confirmations instead of browser pop-ups.", "Notifications et confirmations personnalisées à la place des fenêtres du navigateur."),
            ]},
            {"title": t("Arquitectura", "Architecture", "Architecture"), "items": [
                t("JavaScript sin frameworks, publicado en GitHub Pages.", "Framework-free JavaScript, published on GitHub Pages.", "JavaScript sans framework, publié sur GitHub Pages."),
                t("Supabase: PostgreSQL, autenticación, Row Level Security, funciones en la base de datos y almacenamiento de archivos.", "Supabase: PostgreSQL, authentication, Row Level Security, database functions and file storage.", "Supabase : PostgreSQL, authentification, Row Level Security, fonctions en base de données et stockage de fichiers."),
                t("Tablas de referencia con claves foráneas para tipos, propiedades y estados; los permisos de administrador se aplican también en el servidor.", "Lookup tables with foreign keys for types, ownership and statuses; admin permissions are also enforced on the server.", "Tables de référence avec clés étrangères pour types, propriétés et états ; les droits d’administrateur sont aussi appliqués côté serveur."),
                t("Migración en vivo de los datos sin pérdidas; durante la migración apareció y se corrigió un tipo duplicado por mayúsculas.", "A live data migration with no losses; during the migration a type duplicated only by letter case showed up and was fixed.", "Une migration des données en production sans perte ; pendant la migration, un type dupliqué à cause des majuscules est apparu et a été corrigé."),
                t("Pruebas por capas: pruebas unitarias de las funciones, una prueba en navegador con Playwright y pruebas con datos de prueba en la base real.", "Layered testing: unit tests of the functions, a browser test with Playwright and checks with test data in the real database.", "Tests en couches : tests unitaires des fonctions, un test navigateur avec Playwright et des vérifications avec des données de test dans la vraie base."),
            ]},
        ],
        "stack": ["JavaScript", "Supabase", "PostgreSQL", "Row Level Security", "GitHub Pages", "JSZip", "Playwright"],
        "figures": [("228", t("equipos registrados", "assets recorded", "équipements enregistrés")), ("10 → 2", t("minutos por acta", "minutes per form", "minutes par procès-verbal")), ("~5 h", t("ahorradas al mes", "saved a month", "gagnées par mois")), ("7", t("equipos sin custodio encontrados", "assets with no custodian found", "équipements sans détenteur révélés"))],
        "links": [],
    },
    # ------------------------------------------------------------------ Mapa de red
    {
        "slug": "mapa-red", "name": t("Mapa interactivo de la red", "Interactive network map", "Carte interactive du réseau"),
        "cat": "infra", "status": "on", "start": "2026-06", "end": "2026-12", "private": True, "exp": "eq-soluciones", "edu": None,
        "summary": t(
            "Mapa de los más de 150 equipos de red de la finca, con las torres, los enlaces de origen y de respaldo y una simulación de fallos. Con él, las caídas se resuelven en minutos.",
            "A map of the farm’s 150+ network devices, with the towers, upstream and backup links and a failure simulation. With it, outages are fixed in minutes.",
            "Une carte des plus de 150 équipements réseau de l’exploitation, avec les pylônes, les liaisons amont et de secours et une simulation de pannes. Grâce à elle, les pannes se résolvent en quelques minutes.",
        ),
        "context": t(
            "No había ningún trazado de la red. Cuando algo caía, había que recorrer la finca para encontrar el enlace que fallaba. Hice el mapa en dos meses.",
            "There was no record of the network layout. When something went down, someone had to go around the farm to find the failing link. I built the map in two months.",
            "Il n’existait aucun relevé du réseau. Quand quelque chose tombait en panne, il fallait parcourir l’exploitation pour trouver la liaison défaillante. J’ai réalisé la carte en deux mois.",
        ),
        "sections": [
            {"title": t("Funciones", "Features", "Fonctionnalités"), "items": [
                t("Capas de OpenStreetMap y Esri, planos de las instalaciones georreferenciados y cobertura de los puntos de acceso.", "OpenStreetMap and Esri layers, georeferenced site plans and access-point coverage.", "Fonds OpenStreetMap et Esri, plans des installations géoréférencés et couverture des points d’accès."),
                t("Búsqueda, filtros por varias dimensiones y zoom a la ruta completa de un equipo hasta internet.", "Search, multi-dimensional filters and zoom to a device’s full path to the internet.", "Recherche, filtres multidimensionnels et zoom sur le chemin complet d’un équipement jusqu’à Internet."),
                t("Edición de la topología para administradores.", "Topology editing for administrators.", "Édition de la topologie pour les administrateurs."),
                t("Simulación de fallos en el navegador: muestra qué quedaría sin servicio si cae un equipo y qué enlaces de respaldo lo cubrirían.", "Failure simulation in the browser: it shows what would lose service if a device goes down and which backup links would cover it.", "Simulation de pannes dans le navigateur : elle montre ce qui perdrait le service si un équipement tombe et quelles liaisons de secours prendraient le relais."),
            ]},
            {"title": t("Base de datos", "Database", "Base de données"), "items": [
                t("La topología se guarda en PostgreSQL como lista de adyacencia.", "The topology is stored in PostgreSQL as an adjacency list.", "La topologie est stockée dans PostgreSQL sous forme de liste d’adjacence."),
                t("Consultas recursivas (CTE) para heredar los datos de red de los enlaces de origen.", "Recursive queries (CTEs) to inherit network data from upstream links.", "Requêtes récursives (CTE) pour hériter des données réseau des liaisons amont."),
                t("Triggers que impiden ciclos en la red, bloqueos consultivos por transacción y Row Level Security.", "Triggers that prevent cycles in the network, transaction-scoped advisory locks and Row Level Security.", "Triggers qui empêchent les cycles dans le réseau, verrous consultatifs par transaction et Row Level Security."),
            ]},
        ],
        "note": t("La simulación modela caídas posibles; no es monitoreo en vivo. El monitoreo en vivo lo hace Uptime Kuma.", "The simulation models possible outages; it is not live monitoring. Live monitoring is done by Uptime Kuma.", "La simulation modélise des pannes possibles ; ce n’est pas une supervision en direct. La supervision en direct est assurée par Uptime Kuma."),
        "stack": ["Leaflet 1.9.4", "JavaScript (ES modules)", "Supabase", "PostgreSQL", "OpenStreetMap", "Esri", "GitHub Pages"],
        "figures": [("150+", t("equipos de red", "network devices", "équipements réseau")), ("2", t("meses de trabajo", "months of work", "mois de travail")), (t("días → minutos", "days → minutes", "jours → minutes"), t("para resolver una caída", "to fix an outage", "pour résoudre une panne"))],
        "links": [],
    },
    # ------------------------------------------------------------------ Mapa eléctrico
    {
        "slug": "mapa-electrico", "name": t("Mapa e inventario del área eléctrica", "Electrical area map and inventory", "Carte et inventaire du service électrique"),
        "cat": "infra", "status": "on", "start": "2026", "end": "2026-12", "private": True, "exp": "eq-soluciones", "edu": None,
        "summary": t(
            "Una versión del mapa de la red para el área eléctrica: unos 300 equipos de energía que no estaban registrados en ningún sitio.",
            "A version of the network map for the electrical area: about 300 power devices that had never been recorded anywhere.",
            "Une version de la carte du réseau pour le service électrique : environ 300 équipements d’énergie qui n’étaient recensés nulle part.",
        ),
        "sections": [
            {"title": t("Qué es", "What it is", "Ce que c’est"), "items": [
                t("Misma tecnología que el mapa de la red y el inventario, en una cuenta propia del área eléctrica.", "The same technology as the network map and the inventory, in an account owned by the electrical area.", "La même technologie que la carte du réseau et l’inventaire, sur un compte propre au service électrique."),
                t("Registro y ubicación de unos 300 equipos de energía.", "Records and locations of about 300 power devices.", "Fiche et emplacement d’environ 300 équipements d’énergie."),
            ]},
        ],
        "stack": ["Leaflet", "JavaScript", "Supabase", "PostgreSQL"],
        "figures": [("~300", t("equipos de energía registrados", "power devices recorded", "équipements d’énergie recensés"))],
        "links": [],
    },
    # ------------------------------------------------------------------ Uptime Kuma
    {
        "slug": "uptime-kuma", "name": t("Monitoreo de la red con Uptime Kuma", "Network monitoring with Uptime Kuma", "Supervision du réseau avec Uptime Kuma"),
        "cat": "infra", "status": "on", "start": "2026-11", "end": "2026-12", "private": True, "exp": "eq-soluciones", "edu": None,
        "summary": t(
            "Monitoreo propio en un mini PC reutilizado: vigila más de 50 radioenlaces y más de 15 cámaras y avisa de cada caída en Microsoft Teams.",
            "Self-hosted monitoring on a repurposed mini PC: it watches 50+ radio links and 15+ cameras and reports each outage in Microsoft Teams.",
            "Une supervision auto-hébergée sur un mini-PC réutilisé : elle surveille plus de 50 liaisons radio et plus de 15 caméras et signale chaque panne dans Microsoft Teams.",
        ),
        "context": t(
            "Las caídas se descubrían cuando alguien se quejaba. Comparé LibreNMS y Uptime Kuma y empecé con Uptime Kuma porque se instala y se pone en marcha más rápido. La idea es llegar a todos los equipos de red de la finca.",
            "Outages were discovered when someone complained. I compared LibreNMS and Uptime Kuma and started with Uptime Kuma because it is quicker to install and get running. The goal is to cover every network device on the farm.",
            "Les pannes étaient découvertes quand quelqu’un se plaignait. J’ai comparé LibreNMS et Uptime Kuma et commencé par Uptime Kuma, plus rapide à installer et à mettre en route. L’objectif est de couvrir tous les équipements réseau de l’exploitation.",
        ),
        "sections": [
            {"title": t("El servidor", "The server", "Le serveur"), "items": [
                t("Pasé un Intel NUC de Windows 10 a Ubuntu Server, sin entorno gráfico, administrado por SSH desde otro equipo.", "I moved an Intel NUC from Windows 10 to Ubuntu Server, with no desktop, managed over SSH from another machine.", "J’ai fait passer un Intel NUC de Windows 10 à Ubuntu Server, sans interface graphique, administré en SSH depuis une autre machine."),
                t("Docker Engine instalado desde el repositorio oficial de Docker, con la clave de firma verificada.", "Docker Engine installed from Docker’s official repository, with the signing key verified.", "Docker Engine installé depuis le dépôt officiel de Docker, avec la clé de signature vérifiée."),
                t("Uptime Kuma 2 en un contenedor, con sus datos SQLite en un volumen persistente; arranca solo al reiniciar el equipo.", "Uptime Kuma 2 in a container, with its SQLite data on a persistent volume; it starts on its own after a reboot.", "Uptime Kuma 2 dans un conteneur, avec ses données SQLite sur un volume persistant ; il redémarre seul après un redémarrage."),
                t("Arreglé que la interfaz cableada no tuviera IPv4 (faltaba DHCP en netplan), con una copia previa y netplan try.", "I fixed the wired interface having no IPv4 address (DHCP was missing in netplan), with a backup first and netplan try.", "J’ai corrigé l’absence d’adresse IPv4 sur l’interface filaire (le DHCP manquait dans netplan), avec une sauvegarde préalable et netplan try."),
                t("Definí qué debe incluir la copia de seguridad, teniendo en cuenta el modo WAL de SQLite.", "I defined what the backup must include, taking SQLite’s WAL mode into account.", "J’ai défini le contenu de la sauvegarde en tenant compte du mode WAL de SQLite."),
            ]},
            {"title": t("Los monitores", "The monitors", "Les sondes"), "items": [
                t("Más de 50 radioenlaces y más de 15 cámaras vigilados.", "50+ radio links and 15+ cameras monitored.", "Plus de 50 liaisons radio et plus de 15 caméras supervisées."),
                t("Monitores HTTP para los enlaces punto a punto, con reintentos para evitar falsas alarmas.", "HTTP monitors for the point-to-point links, with retries to avoid false alarms.", "Sondes HTTP pour les liaisons point à point, avec nouvelles tentatives pour éviter les fausses alertes."),
                t("Quité una falsa alarma causada por un certificado autofirmado: no validar TLS solo en los equipos propios de la red local.", "I removed a false alarm caused by a self-signed certificate: TLS validation is skipped only for our own devices on the local network.", "J’ai supprimé une fausse alerte due à un certificat auto-signé : la validation TLS n’est désactivée que pour nos propres équipements du réseau local."),
            ]},
            {"title": t("Los avisos", "Alerts", "Les alertes"), "items": [
                t("Avisos en un canal de Microsoft Teams mediante un webhook de Workflows, probados con un envío de prueba.", "Alerts in a Microsoft Teams channel through a Workflows webhook, checked with a test message.", "Alertes dans un canal Microsoft Teams via un webhook Workflows, vérifiées par un envoi de test."),
                t("Un vigilante externo, healthchecks.io, recibe una señal cada minuto (periodo de 1 minuto y margen de 1 minuto) y avisa si el propio servidor deja de responder.", "An external watchdog, healthchecks.io, receives a signal every minute (1-minute period, 1-minute grace) and alerts if the server itself stops responding.", "Un contrôle externe, healthchecks.io, reçoit un signal chaque minute (période d’une minute, marge d’une minute) et alerte si le serveur lui-même cesse de répondre."),
                t("En una caída general de la red llegó el aviso del vigilante externo, aunque los avisos de cada equipo no podían salir.", "During a full network outage, the external watchdog’s alert arrived even though the per-device alerts could not get out.", "Lors d’une panne générale du réseau, l’alerte du contrôle externe est arrivée alors que les alertes par équipement ne pouvaient pas sortir."),
            ]},
        ],
        "stack": ["Ubuntu Server", "Docker", "Uptime Kuma 2", "SQLite", "netplan", "SSH", "healthchecks.io", "Microsoft Teams Workflows"],
        "figures": [("50+", t("radioenlaces vigilados", "radio links monitored", "liaisons radio supervisées")), ("15+", t("cámaras vigiladas", "cameras monitored", "caméras supervisées")), ("~2 min", t("para el aviso si cae el servidor", "to alert if the server goes down", "pour alerter si le serveur tombe"))],
        "links": [],
    },
    # ------------------------------------------------------------------ Data center
    {
        "slug": "data-center", "name": t("Plan de traslado del data center y traspaso", "Data center move plan and handover", "Plan de déménagement du data center et passation"),
        "cat": "infra", "status": "done", "start": "2026-11", "end": "2026-12", "private": True, "exp": "eq-soluciones", "edu": None,
        "summary": t(
            "Plan técnico para llevar el data center de la finca a una nueva sede en 11 etapas, y toda la documentación para que el trabajo siga después de mi salida.",
            "A technical plan to move the farm’s data center to a new site in 11 stages, plus all the documentation so the work can continue after I leave.",
            "Un plan technique pour déplacer le data center de l’exploitation vers un nouveau site en 11 étapes, et toute la documentation pour que le travail continue après mon départ.",
        ),
        "sections": [
            {"title": t("El plan", "The plan", "Le plan"), "items": [
                t("Qué equipos se trasladan a la nueva sede y cuáles se quedan.", "Which equipment moves to the new site and which stays.", "Quels équipements partent vers le nouveau site et lesquels restent."),
                t("Plan de reversión de los enlaces hacia los alimentadores automáticos y las cámaras.", "A rollback plan for the links to the automatic feeders and the cameras.", "Un plan de retour arrière pour les liaisons vers les distributeurs automatiques d’aliment et les caméras."),
                t("Orden para mover el firewall y el switch central sin chocar con la red del router principal.", "The order in which to move the firewall and the core switch without clashing with the main router’s network.", "L’ordre de déplacement du pare-feu et du commutateur cœur sans conflit avec le réseau du routeur principal."),
                t("Coordinación con el proveedor de la fibra nueva y con los equipos de operaciones y compras.", "Coordination with the new fiber provider and with the operations and purchasing teams.", "Coordination avec le fournisseur de la nouvelle fibre et avec les équipes d’exploitation et d’achats."),
            ]},
            {"title": t("Lo que quedó hecho", "What was done", "Ce qui est fait"), "items": [
                t("Mis tres acciones del acta, terminadas el 4 de diciembre de 2026.", "My three actions from the meeting record, completed on 4 December 2026.", "Mes trois actions du compte rendu, terminées le 4 décembre 2026."),
                t("Primera etapa, el 7 de diciembre: lo que colgaba del firewall y del switch central pasó al router principal.", "First stage, on 7 December: everything that depended on the firewall and the core switch moved to the main router.", "Première étape, le 7 décembre : tout ce qui dépendait du pare-feu et du commutateur cœur est passé sur le routeur principal."),
            ]},
            {"title": t("Documentación", "Documentation", "Documentation"), "items": [
                t("Informe técnico del área (27 de noviembre de 2026).", "Technical report on the IT area (27 November 2026).", "Rapport technique du service (27 novembre 2026)."),
                t("Diagrama interactivo de la red del data center: antes, ahora y el plan, con puertos y la lista de datos que faltan.", "Interactive diagram of the data center network: before, now and the plan, with ports and the list of missing data.", "Schéma interactif du réseau du data center : avant, maintenant et le plan, avec les ports et la liste des données manquantes."),
                t("Informe de salida de 26 páginas, con funciones, plataformas, proveedores, riesgos y plan de transición hasta marzo de 2027.", "A 26-page exit report, with duties, platforms, vendors, risks and a transition plan up to March 2027.", "Un rapport de départ de 26 pages, avec missions, plateformes, fournisseurs, risques et plan de transition jusqu’en mars 2027."),
            ]},
        ],
        "stack": ["Sophos XGS", "Aruba 2930F", "MikroTik", "Cambium", "Ubiquiti"],
        "figures": [("11", t("etapas del traslado", "stages of the move", "étapes du déménagement")), ("3 / 3", t("acciones terminadas", "actions completed", "actions terminées")), ("26", t("páginas del informe de salida", "pages in the exit report", "pages du rapport de départ"))],
        "links": [],
    },
    # ------------------------------------------------------------------ Microsoft 365
    {
        "slug": "microsoft-365", "name": t("Automatización de Microsoft 365", "Microsoft 365 automation", "Automatisation de Microsoft 365"),
        "cat": "infra", "status": "done", "start": "2026", "end": "2026-12", "private": True, "exp": "eq-soluciones", "edu": None,
        "summary": t(
            "Grupos dinámicos con PowerShell, un reporte de licencias y cinco licencias liberadas en el tenant compartido por dos empresas.",
            "Dynamic groups with PowerShell, a license report and five licenses freed in a tenant shared by two companies.",
            "Groupes dynamiques avec PowerShell, un rapport de licences et cinq licences libérées dans un tenant partagé par deux entreprises.",
        ),
        "sections": [
            {"title": t("Qué hice", "What I did", "Ce que j’ai fait"), "items": [
                t("Grupo de distribución dinámico de más de 30 usuarios con un filtro de destinatarios en PowerShell, porque el portal no filtra por dominio.", "A dynamic distribution group of 30+ users with a recipient filter in PowerShell, because the portal cannot filter by domain.", "Un groupe de distribution dynamique de plus de 30 utilisateurs avec un filtre de destinataires en PowerShell, car le portail ne filtre pas par domaine."),
                t("Script que asigna a cada usuario su empresa según el dominio del correo, probado de punta a punta con una cuenta real.", "A script that assigns each user their company from their email domain, tested end to end on a real account.", "Un script qui attribue à chaque utilisateur son entreprise selon le domaine de son adresse, testé de bout en bout sur un vrai compte."),
                t("Detecté que la cuenta del área no tenía el rol de Administrador de Exchange y por eso algunos parámetros se ignoraban sin error.", "I found that the IT account lacked the Exchange Administrator role, which is why some parameters were ignored without any error.", "J’ai découvert que le compte du service n’avait pas le rôle d’administrateur Exchange, d’où certains paramètres ignorés sans erreur."),
                t("Reporte de licencias de 132 usuarios con filtros, orden y exportación completa; las cuentas de invitado quedaron como «no aplica».", "A license report for 132 users with filters, sorting and a full export; guest accounts were marked as “not applicable”.", "Un rapport de licences de 132 utilisateurs avec filtres, tri et export complet ; les comptes invités ont été classés « sans objet »."),
                t("Cinco licencias liberadas al convertir buzones en buzones compartidos, y listas de distribución para las dos empresas.", "Five licenses freed by converting mailboxes to shared mailboxes, and distribution lists for both companies.", "Cinq licences libérées en convertissant des boîtes aux lettres en boîtes partagées, et des listes de distribution pour les deux entreprises."),
            ]},
        ],
        "stack": ["Microsoft 365", "Exchange Online", "PowerShell", "ExchangeOnlineManagement"],
        "figures": [("30+", t("usuarios en el grupo dinámico", "users in the dynamic group", "utilisateurs dans le groupe dynamique")), ("132", t("usuarios en el reporte", "users in the report", "utilisateurs dans le rapport")), ("5", t("licencias liberadas", "licenses freed", "licences libérées"))],
        "links": [],
    },
    # ------------------------------------------------------------------ Comparador
    {
        "slug": "comparador-portatiles", "name": t("Comparador de precios de portátiles", "Laptop price comparison", "Comparateur de prix d’ordinateurs portables"),
        "cat": "infra", "status": "done", "start": "2026", "end": "2026", "private": True, "exp": "eq-soluciones", "edu": None,
        "summary": t(
            "Comparación de 329 portátiles de 16 tiendas de Ecuador en una herramienta HTML interactiva, para decidir compras de equipos.",
            "A comparison of 329 laptops from 16 stores in Ecuador in an interactive HTML tool, to decide equipment purchases.",
            "Une comparaison de 329 ordinateurs portables de 16 magasins d’Équateur dans un outil HTML interactif, pour décider des achats.",
        ),
        "sections": [
            {"title": t("Qué hice", "What I did", "Ce que j’ai fait"), "items": [
                t("Reuní 329 modelos de 16 tiendas en una sola herramienta HTML interactiva y en un CSV.", "I gathered 329 models from 16 stores into a single interactive HTML tool and a CSV.", "J’ai rassemblé 329 modèles de 16 magasins dans un seul outil HTML interactif et un CSV."),
                t("Extendí el método a Amazon, por bloques de precio de 5 dólares y solo con marcas principales.", "I extended the method to Amazon, in $5 price blocks and with major brands only.", "J’ai étendu la méthode à Amazon, par tranches de prix de 5 dollars et avec les grandes marques uniquement."),
            ]},
        ],
        "stack": ["HTML", "JavaScript", "CSV"],
        "figures": [("329", t("portátiles", "laptops", "portables")), ("16", t("tiendas", "stores", "magasins"))],
        "links": [],
    },
    # ------------------------------------------------------------------ MDN
    {
        "slug": "mdn", "name": t("Contribuciones a MDN Web Docs", "Contributions to MDN Web Docs", "Contributions à MDN Web Docs"),
        "cat": "oss", "status": "review", "start": "2026-01", "end": None, "private": False, "exp": None, "edu": None,
        "summary": t(
            "Corregí un error que llevaba tres años y medio en la guía «Using classes» de MDN y llevé la corrección a las traducciones al chino y al francés.",
            "I fixed a bug that had been in MDN’s “Using classes” guide for three and a half years and carried the fix over to the Chinese and French translations.",
            "J’ai corrigé une erreur présente depuis trois ans et demi dans le guide « Using classes » de MDN et reporté la correction dans les traductions chinoise et française.",
        ),
        "sections": [
            {"title": t("El error", "The bug", "L’erreur"), "items": [
                t("Un ejemplo de la guía devolvía una marca de tiempo Unix en lugar de un objeto Date, al contrario de lo que decía el texto.", "An example in the guide returned a Unix timestamp instead of a Date object, the opposite of what the text said.", "Un exemple du guide renvoyait un horodatage Unix au lieu d’un objet Date, contrairement à ce que disait le texte."),
            ]},
            {"title": t("Las solicitudes de cambio", "The pull requests", "Les pull requests"), "items": [
                t("mdn/content #42890: un responsable de MDN la revisó, la ajustó y la aceptó en enero de 2026.", "mdn/content #42890: an MDN maintainer reviewed, refined and merged it in January 2026.", "mdn/content #42890 : un mainteneur de MDN l’a relue, ajustée et fusionnée en janvier 2026."),
                t("mdn/translated-content #40401 (chino): aceptada.", "mdn/translated-content #40401 (Chinese): merged.", "mdn/translated-content #40401 (chinois) : fusionnée."),
                t("mdn/translated-content #40400 (francés): en revisión.", "mdn/translated-content #40400 (French): in review.", "mdn/translated-content #40400 (français) : en relecture."),
            ]},
        ],
        "stack": ["JavaScript", "Markdown", "Git", "GitHub"],
        "figures": [("3,5", t("años que llevaba el error", "years the bug had been there", "années de présence de l’erreur")), ("2", t("solicitudes aceptadas", "pull requests merged", "pull requests fusionnées")), ("1", t("en revisión", "in review", "en relecture"))],
        "links": [
            (t("mdn/content #42890 (aceptada)", "mdn/content #42890 (merged)", "mdn/content #42890 (fusionnée)"), "https://github.com/mdn/content/pull/42890"),
            (t("Traducción al chino #40401 (aceptada)", "Chinese translation #40401 (merged)", "Traduction chinoise #40401 (fusionnée)"), "https://github.com/mdn/translated-content/pull/40401"),
            (t("Traducción al francés #40400 (en revisión)", "French translation #40400 (in review)", "Traduction française #40400 (en relecture)"), "https://github.com/mdn/translated-content/pull/40400"),
        ],
    },
    # ------------------------------------------------------------------ CPython
    {
        "slug": "cpython", "name": t("Corrección en la documentación de CPython", "CPython documentation fix", "Correction de la documentation de CPython"),
        "cat": "oss", "status": "review", "start": "2026-01", "end": None, "private": False, "exp": None, "edu": None,
        "summary": t(
            "Propuse aclarar una referencia imprecisa en la documentación de Python: el texto hablaba de «nuestro ejemplo» cuando entre la frase y el ejemplo había otros cinco.",
            "I proposed clarifying an imprecise reference in Python’s documentation: the text spoke of “our example” when there were five other examples between the sentence and the one it meant.",
            "J’ai proposé de clarifier une référence imprécise dans la documentation de Python : le texte parlait de « notre exemple » alors que cinq autres exemples séparaient la phrase de celui visé.",
        ),
        "sections": [
            {"title": t("Estado", "Status", "État"), "items": [
                t("python/cpython #144219, abierta en enero de 2026; cambia una línea de texto y espera revisión.", "python/cpython #144219, opened in January 2026; it changes one line of text and is awaiting review.", "python/cpython #144219, ouverte en janvier 2026 ; elle modifie une ligne de texte et attend une relecture."),
            ]},
        ],
        "stack": ["Python", "reStructuredText", "Git", "GitHub"],
        "figures": [],
        "links": [(t("python/cpython #144219", "python/cpython #144219", "python/cpython #144219"), "https://github.com/python/cpython/pull/144219")],
    },
    # ------------------------------------------------------------------ Ambrosini Ballet
    {
        "slug": "ambrosini-ballet", "name": t("Ambrosini Ballet"), "cat": "web", "status": "done",
        "start": None, "end": "2025-02", "private": False, "exp": None, "edu": "harvard",
        "summary": t(
            "Mi proyecto final de CS50x: una aplicación en Flask para llevar los estudiantes y los pagos de la academia de ballet de mi hermana.",
            "My CS50x final project: a Flask app to manage the students and payments of my sister’s ballet school.",
            "Mon projet final de CS50x : une application Flask pour gérer les élèves et les paiements de l’école de ballet de ma sœur.",
        ),
        "context": t(
            "Quería salir del entorno del curso, así que la escribí y la probé en PythonAnywhere, y casi toda en español.",
            "I wanted to step outside the course environment, so I wrote and tested it on PythonAnywhere, and mostly in Spanish.",
            "Je voulais sortir de l’environnement du cours : je l’ai donc écrite et testée sur PythonAnywhere, et presque entièrement en espagnol.",
        ),
        "sections": [
            {"title": t("Funciones", "Features", "Fonctionnalités"), "items": [
                t("Solicitudes de registro que aprueba la administradora, inicio de sesión y cambio de contraseñas.", "Registration requests approved by the administrator, login and password changes.", "Demandes d’inscription validées par l’administratrice, connexion et changement de mot de passe."),
                t("Registro de pagos por parte de cada estudiante y vista de pagos y usuarios para la administración.", "Payment records entered by each student, and payment and user views for the administration.", "Enregistrement des paiements par chaque élève, et vues des paiements et des utilisateurs pour l’administration."),
                t("Contraseñas cifradas con Werkzeug, sesiones de Flask y un decorador que exige iniciar sesión.", "Passwords hashed with Werkzeug, Flask sessions and a decorator that requires login.", "Mots de passe chiffrés avec Werkzeug, sessions Flask et un décorateur qui exige la connexion."),
            ]},
        ],
        "stack": ["Python", "Flask", "MySQL", "Jinja", "HTML", "CSS", "PythonAnywhere"],
        "figures": [],
        "links": [
            (t("Código en GitHub", "Code on GitHub", "Code sur GitHub"), "https://github.com/gabriel-1607/ambrosini-ballet"),
            (t("Vídeo de demostración", "Demo video", "Vidéo de démonstration"), "https://www.youtube.com/watch?v=3mj9XCQ4IpQ"),
        ],
    },
    # ------------------------------------------------------------------ Speller
    {
        "slug": "speller", "name": t("Speller · corrector ortográfico en C", "Speller · a spell checker in C", "Speller · correcteur orthographique en C"),
        "cat": "curso", "status": "done", "start": None, "end": None, "private": False, "exp": None, "edu": "harvard",
        "summary": t(
            "Ejercicio de CS50x: un corrector ortográfico en C que carga un diccionario de más de 140 000 palabras en una tabla hash.",
            "A CS50x problem set: a spell checker in C that loads a dictionary of more than 140,000 words into a hash table.",
            "Un exercice de CS50x : un correcteur orthographique en C qui charge un dictionnaire de plus de 140 000 mots dans une table de hachage.",
        ),
        "sections": [
            {"title": t("Qué practica", "What it practices", "Ce qu’il fait pratiquer"), "items": [
                t("Tablas hash, listas enlazadas y gestión manual de memoria.", "Hash tables, linked lists and manual memory management.", "Tables de hachage, listes chaînées et gestion manuelle de la mémoire."),
                t("Lectura de archivos y medición del tiempo de cada operación.", "File reading and timing each operation.", "Lecture de fichiers et mesure du temps de chaque opération."),
            ]},
        ],
        "stack": ["C"],
        "figures": [("140 000+", t("palabras en el diccionario", "words in the dictionary", "mots dans le dictionnaire"))],
        "links": [(t("Enunciado del ejercicio", "Problem statement", "Énoncé de l’exercice"), "https://cs50.harvard.edu/x/psets/5/speller/")],
    },
    # ------------------------------------------------------------------ Sitio latín
    {
        "slug": "sitio-latin", "name": t("Sitio del curso de latín", "Latin course website", "Site du cours de latin"),
        "cat": "doc", "status": "on", "start": "2026-01", "end": None, "private": False, "exp": "latin", "edu": None,
        "summary": t(
            "Sitio de mi curso de gramática latina en línea: horario, archivos de cada clase y enlaces a textos y diccionarios de referencia.",
            "Website of my online Latin grammar course: schedule, files for each class and links to reference texts and dictionaries.",
            "Site de mon cours de grammaire latine en ligne : horaire, fichiers de chaque séance et liens vers des textes et dictionnaires de référence.",
        ),
        "sections": [
            {"title": t("Qué tiene", "What it has", "Contenu"), "items": [
                t("Programación del curso y enlace a la clase.", "Course schedule and link to the class.", "Programme du cours et lien vers la séance."),
                t("Carpeta con los recursos de cada clase.", "A folder with the resources of each class.", "Un dossier avec les ressources de chaque séance."),
                t("Enlaces a textos latinos y diccionarios de referencia.", "Links to Latin texts and reference dictionaries.", "Des liens vers des textes latins et des dictionnaires de référence."),
                t("Diseño que se adapta a cualquier pantalla.", "A layout that adapts to any screen.", "Une mise en page qui s’adapte à tous les écrans."),
            ]},
        ],
        "stack": ["HTML", "CSS", "GitHub Pages"],
        "figures": [],
        "links": [(t("Abrir el sitio", "Open the website", "Ouvrir le site"), "https://gabriel-1607.github.io/latin/"), (t("Código", "Code", "Code"), "https://github.com/gabriel-1607/latin")],
    },
    # ------------------------------------------------------------------ Sitio cliente
    {
        "slug": "sitio-cliente", "name": t("Sitio web personal para una clienta", "Personal website for a client", "Site personnel pour une cliente"),
        "cat": "doc", "status": "done", "start": None, "end": None, "private": False, "exp": None, "edu": None,
        "summary": t(
            "Sitio personal adaptable a cualquier pantalla, hecho por encargo y de forma independiente.",
            "A responsive personal website, built to order as an independent job.",
            "Un site personnel adaptable à tous les écrans, réalisé sur commande en indépendant.",
        ),
        "sections": [],
        "stack": ["HTML", "CSS", "GitHub Pages"],
        "figures": [],
        "links": [(t("Abrir el sitio", "Open the website", "Ouvrir le site"), "https://anaisabelreyes02.github.io/")],
    },
]
