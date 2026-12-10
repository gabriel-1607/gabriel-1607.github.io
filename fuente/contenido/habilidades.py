# -*- coding: utf-8 -*-
"""Habilidades (por categorías, cada una con su ficha) e idiomas.

Habilidad: {slug, area, title, intro, groups: [{title, items: [str o t()]}], ev: [slugs de proyectos,
puestos o formación donde la usé]}. No se ponen niveles numéricos inventados.
"""
from .base import t

HABILIDADES = [
    {
        "slug": "django", "area": "tec",
        "title": t("Python y Django", "Python and Django", "Python et Django"),
        "intro": t(
            "Mi stack principal para aplicaciones web: Django con PostgreSQL, desplegado en Railway (y antes en PythonAnywhere).",
            "My main stack for web applications: Django with PostgreSQL, deployed on Railway (and before that on PythonAnywhere).",
            "Ma pile principale pour les applications web : Django avec PostgreSQL, déployé sur Railway (et auparavant sur PythonAnywhere).",
        ),
        "groups": [
            {"title": t("Python"), "items": [
                t("Programación orientada a objetos: herencia, métodos especiales", "Object-oriented programming: inheritance, special methods", "Programmation orientée objet : héritage, méthodes spéciales"),
                t("Excepciones, incluidas excepciones propias", "Exceptions, including custom exceptions", "Exceptions, y compris des exceptions personnalisées"),
                t("Estructuras de datos: listas, diccionarios, tuplas, conjuntos y serialización a JSON", "Data structures: lists, dictionaries, tuples, sets and JSON serialization", "Structures de données : listes, dictionnaires, tuples, ensembles et sérialisation JSON"),
                t("Funciones: lambdas y decoradores", "Functions: lambdas and decorators", "Fonctions : lambdas et décorateurs"),
                t("Comprensiones de listas", "List comprehensions", "Compréhensions de listes"),
                t("Entornos virtuales, paquetes y módulos", "Virtual environments, packages and modules", "Environnements virtuels, paquets et modules"),
                t("Pruebas con unittest y depuración", "Testing with unittest and debugging", "Tests avec unittest et débogage"),
            ]},
            {"title": t("Django"), "items": [
                t("Modelos, objetos relacionados, consultas y métodos de QuerySet", "Models, related objects, queries and QuerySet methods", "Modèles, objets liés, requêtes et méthodes de QuerySet"),
                t("Opciones Meta: modelos abstractos y restricciones", "Meta options: abstract models and constraints", "Options Meta : modèles abstraits et contraintes"),
                t("Vistas, decoradores (inicio de sesión obligatorio, métodos HTTP) y validación de peticiones", "Views, decorators (login required, HTTP methods) and request validation", "Vues, décorateurs (connexion obligatoire, méthodes HTTP) et validation des requêtes"),
                t("Plantillas y contexto", "Templates and context", "Gabarits et contexte"),
                t("Respuestas JSON y serialización", "JSON responses and serialization", "Réponses JSON et sérialisation"),
                t("Formularios, ModelForm y su validación", "Forms, ModelForm and their validation", "Formulaires, ModelForm et leur validation"),
                t("Autenticación, permisos y panel de administración", "Authentication, permissions and the admin site", "Authentification, permissions et interface d’administration"),
                t("Paginación y framework de mensajes, conectado a respuestas JSON", "Pagination and the messages framework, connected to JSON responses", "Pagination et framework de messages, relié aux réponses JSON"),
                t("Migraciones", "Migrations", "Migrations"),
            ]},
            {"title": t("Otras herramientas", "Other tools", "Autres outils"), "items": ["Flask", "Jinja", "Selenium", "Beautiful Soup", "Werkzeug"]},
        ],
        "ev": ["sep", "ambrosini-ballet", "harvard"],
    },
    {
        "slug": "javascript", "area": "tec",
        "title": t("JavaScript, HTML y CSS", "JavaScript, HTML and CSS", "JavaScript, HTML et CSS"),
        "intro": t(
            "JavaScript asíncrono sin frameworks cuando el proyecto no los necesita, HTML semántico y CSS adaptable a cualquier pantalla.",
            "Asynchronous JavaScript with no framework when the project does not need one, semantic HTML and CSS that adapts to any screen.",
            "JavaScript asynchrone sans framework quand le projet n’en a pas besoin, HTML sémantique et CSS adapté à tous les écrans.",
        ),
        "groups": [
            {"title": t("JavaScript"), "items": [
                t("Módulos ES", "ES modules", "Modules ES"),
                t("Fetch API, JSON y técnicas asíncronas (async/await)", "Fetch API, JSON and asynchronous techniques (async/await)", "Fetch API, JSON et techniques asynchrones (async/await)"),
                t("Manipulación del DOM y eventos", "DOM manipulation and events", "Manipulation du DOM et événements"),
                t("Plantillas con elementos template y Web Components", "Templating with template elements and Web Components", "Gabarits avec éléments template et Web Components"),
                t("Leaflet para mapas", "Leaflet for maps", "Leaflet pour les cartes"),
            ]},
            {"title": t("Bootstrap"), "items": [
                t("Diseño adaptable con la rejilla", "Responsive layout with the grid", "Mise en page adaptative avec la grille"),
                t("Scrollspy, carruseles, desplegables, avisos y modales", "Scrollspy, carousels, collapsibles, toasts and modals", "Scrollspy, carrousels, panneaux repliables, notifications et fenêtres modales"),
                t("Estilos de formularios, utilidades y animaciones", "Form styling, utilities and animations", "Style des formulaires, utilitaires et animations"),
            ]},
            {"title": t("HTML y CSS", "HTML and CSS", "HTML et CSS"), "items": [
                t("Secciones y etiquetas semánticas, también para el posicionamiento en buscadores", "Semantic sections and tags, also for search engine optimization", "Sections et balises sémantiques, aussi pour le référencement"),
                t("Animaciones y transiciones", "Animations and transitions", "Animations et transitions"),
                t("Diseño adaptable con media queries", "Responsive layout with media queries", "Mise en page adaptative avec media queries"),
                t("Expresiones regulares en Python, JavaScript y VS Code", "Regular expressions in Python, JavaScript and VS Code", "Expressions régulières en Python, JavaScript et VS Code"),
            ]},
        ],
        "ev": ["sep", "inventario", "mapa-red", "sitio-latin", "sitio-cliente"],
    },
    {
        "slug": "bases-de-datos", "area": "tec",
        "title": t("Bases de datos", "Databases", "Bases de données"),
        "intro": t(
            "Modelado de datos y SQL, con PostgreSQL como base principal, sola o a través de Supabase.",
            "Data modeling and SQL, with PostgreSQL as my main database, on its own or through Supabase.",
            "Modélisation des données et SQL, avec PostgreSQL comme base principale, seule ou via Supabase.",
        ),
        "groups": [
            {"title": t("PostgreSQL y Supabase", "PostgreSQL and Supabase", "PostgreSQL et Supabase"), "items": [
                t("Consultas recursivas (CTE) y listas de adyacencia", "Recursive queries (CTEs) and adjacency lists", "Requêtes récursives (CTE) et listes d’adjacence"),
                t("Triggers, funciones y bloqueos consultivos por transacción", "Triggers, functions and transaction-scoped advisory locks", "Triggers, fonctions et verrous consultatifs par transaction"),
                t("Row Level Security, permisos y GRANT explícitos", "Row Level Security, permissions and explicit GRANTs", "Row Level Security, droits et GRANT explicites"),
                t("Autenticación, funciones RPC y almacenamiento de archivos de Supabase", "Supabase authentication, RPC functions and file storage", "Authentification, fonctions RPC et stockage de fichiers de Supabase"),
                t("Claves foráneas con ON UPDATE CASCADE y migraciones en vivo", "Foreign keys with ON UPDATE CASCADE and live migrations", "Clés étrangères avec ON UPDATE CASCADE et migrations en production"),
            ]},
            {"title": t("Otros motores", "Other engines", "Autres moteurs"), "items": [
                t("MySQL (Ambrosini Ballet)", "MySQL (Ambrosini Ballet)", "MySQL (Ambrosini Ballet)"),
                t("SQLite (Django en desarrollo y Uptime Kuma, con su modo WAL)", "SQLite (Django in development and Uptime Kuma, with its WAL mode)", "SQLite (Django en développement et Uptime Kuma, avec son mode WAL)"),
                t("SQL Server 2014: plan de recuperación de la base del sistema de producción", "SQL Server 2014: recovery plan for the production system’s database", "SQL Server 2014 : plan de reprise de la base du système de production"),
            ]},
            {"title": t("Diseño", "Design", "Conception"), "items": [
                t("Diseño de bases relacionales y SQL a mano", "Relational database design and hand-written SQL", "Conception de bases relationnelles et SQL écrit à la main"),
                t("ORM de Django y migraciones", "The Django ORM and migrations", "L’ORM de Django et les migrations"),
            ]},
        ],
        "ev": ["inventario", "mapa-red", "sep", "ambrosini-ballet", "uptime-kuma"],
    },
    {
        "slug": "pruebas-y-entrega", "area": "tec",
        "title": t("Pruebas, control de versiones y despliegue", "Testing, version control and deployment", "Tests, gestion de versions et déploiement"),
        "intro": t(
            "Pruebas automáticas, Git con solicitudes de cambio y despliegue en servicios gestionados.",
            "Automated tests, Git with pull requests, and deployment on managed services.",
            "Tests automatisés, Git avec pull requests et déploiement sur des services gérés.",
        ),
        "groups": [
            {"title": t("Pruebas", "Testing", "Tests"), "items": [
                t("unittest y el framework de pruebas de Django", "unittest and Django’s test framework", "unittest et le framework de tests de Django"),
                t("Pruebas de extremo a extremo en el navegador con Selenium", "End-to-end browser tests with Selenium", "Tests de bout en bout dans le navigateur avec Selenium"),
                t("Pruebas de humo con Playwright", "Smoke tests with Playwright", "Tests de fumée avec Playwright"),
            ]},
            {"title": t("Git y GitHub"), "items": [
                t("Ramas, conflictos de fusión, forks y solicitudes de cambio", "Branches, merge conflicts, forks and pull requests", "Branches, conflits de fusion, forks et pull requests"),
                t("Contribuciones aceptadas en MDN Web Docs", "Merged contributions to MDN Web Docs", "Contributions fusionnées sur MDN Web Docs"),
            ]},
            {"title": t("Despliegue", "Deployment", "Déploiement"), "items": ["Railway", "GitHub Pages", "PythonAnywhere",
                t("Variables de entorno y configuración por entorno", "Environment variables and per-environment settings", "Variables d’environnement et configuration par environnement")]},
        ],
        "ev": ["sep", "mdn", "cpython", "inventario"],
    },
    {
        "slug": "redes", "area": "tec",
        "title": t("Redes", "Networking", "Réseaux"),
        "intro": t(
            "Redes de campo con radioenlaces, Wi-Fi, VLAN y firewall, en una finca de más de 25 ubicaciones.",
            "Field networks with radio links, Wi-Fi, VLANs and a firewall, across a farm with 25+ sites.",
            "Réseaux de terrain avec liaisons radio, Wi-Fi, VLAN et pare-feu, sur une exploitation de plus de 25 sites.",
        ),
        "groups": [
            {"title": t("Radioenlaces y Wi-Fi", "Radio links and Wi-Fi", "Liaisons radio et Wi-Fi"), "items": [
                t("Radioenlaces punto a punto y multipunto de Cambium, MikroTik y Ubiquiti (airOS)", "Point-to-point and multipoint radio links from Cambium, MikroTik and Ubiquiti (airOS)", "Liaisons radio point à point et multipoint Cambium, MikroTik et Ubiquiti (airOS)"),
                t("Alineación de antenas", "Antenna alignment", "Alignement d’antennes"),
                t("Puntos de acceso Cambium gestionados en la nube, redes Wi-Fi y alta por MAC", "Cloud-managed Cambium access points, Wi-Fi networks and MAC enrollment", "Points d’accès Cambium gérés dans le cloud, réseaux Wi-Fi et enregistrement par MAC"),
            ]},
            {"title": t("Conmutación, enrutamiento y seguridad", "Switching, routing and security", "Commutation, routage et sécurité"), "items": [
                t("VLAN y su llegada a cada ubicación", "VLANs and extending them to each site", "VLAN et leur extension à chaque site"),
                t("Reglas de firewall en Sophos XGS", "Firewall rules on Sophos XGS", "Règles de pare-feu sur Sophos XGS"),
                t("Switch central Aruba 2930F", "Aruba 2930F core switch", "Commutateur cœur Aruba 2930F"),
                t("Routers MikroTik con RouterOS y Winbox", "MikroTik routers with RouterOS and Winbox", "Routeurs MikroTik avec RouterOS et Winbox"),
                t("DHCP, direccionamiento IP y control de acceso por MAC", "DHCP, IP addressing and MAC-based access control", "DHCP, adressage IP et contrôle d’accès par MAC"),
            ]},
            {"title": t("Diagnóstico y documentación", "Troubleshooting and documentation", "Diagnostic et documentation"), "items": [
                t("Trazado de rutas desde la salida a internet hasta cada punto de acceso", "Tracing paths from the internet edge to each access point", "Traçage des chemins depuis la sortie Internet jusqu’à chaque point d’accès"),
                t("Mapas de topología y diagramas de data center", "Topology maps and data center diagrams", "Cartes de topologie et schémas de data center"),
                t("Planificación de traslados con plan de reversión", "Move planning with a rollback plan", "Planification de déménagements avec plan de retour arrière"),
            ]},
        ],
        "ev": ["eq-soluciones", "mapa-red", "data-center", "uptime-kuma"],
    },
    {
        "slug": "servidores", "area": "tec",
        "title": t("Servidores, Linux y monitoreo", "Servers, Linux and monitoring", "Serveurs, Linux et supervision"),
        "intro": t(
            "Servidores Linux por SSH, contenedores y monitoreo con avisos, además de virtualización y Windows.",
            "Linux servers over SSH, containers and monitoring with alerts, plus virtualization and Windows.",
            "Serveurs Linux en SSH, conteneurs et supervision avec alertes, ainsi que virtualisation et Windows.",
        ),
        "groups": [
            {"title": t("Linux"), "items": ["Ubuntu Server", "SSH", "netplan", t("Instalación de sistemas desde USB", "OS installation from USB", "Installation de systèmes depuis une clé USB")]},
            {"title": t("Contenedores y monitoreo", "Containers and monitoring", "Conteneurs et supervision"), "items": [
                t("Docker Engine desde el repositorio oficial y volúmenes persistentes", "Docker Engine from the official repository and persistent volumes", "Docker Engine depuis le dépôt officiel et volumes persistants"),
                t("Uptime Kuma: monitores HTTP y de ping, reintentos y avisos", "Uptime Kuma: HTTP and ping monitors, retries and alerts", "Uptime Kuma : sondes HTTP et ping, nouvelles tentatives et alertes"),
                t("healthchecks.io como vigilante externo", "healthchecks.io as an external watchdog", "healthchecks.io comme contrôle externe"),
                t("Avisos en Microsoft Teams mediante webhooks de Workflows", "Microsoft Teams alerts through Workflows webhooks", "Alertes Microsoft Teams via des webhooks Workflows"),
            ]},
            {"title": t("Virtualización y Windows", "Virtualization and Windows", "Virtualisation et Windows"), "items": [
                "VMware ESXi", "Windows Server", "Windows 10/11",
                t("Acceso remoto desatendido con AnyDesk, también en macOS", "Unattended remote access with AnyDesk, also on macOS", "Accès à distance sans surveillance avec AnyDesk, aussi sur macOS"),
                t("Licencias de Windows: OEM, KMS y Retail", "Windows licensing: OEM, KMS and Retail", "Licences Windows : OEM, KMS et Retail"),
            ]},
        ],
        "ev": ["uptime-kuma", "eq-soluciones"],
    },
    {
        "slug": "microsoft-365", "area": "tec",
        "title": t("Microsoft 365 y soporte de TI", "Microsoft 365 and IT support", "Microsoft 365 et support informatique"),
        "intro": t(
            "Administración de la nube de oficina y soporte de niveles 1 a 3 a usuarios y equipos.",
            "Administering the office cloud and Level 1 to 3 support for users and devices.",
            "Administration du cloud bureautique et support de niveaux 1 à 3 aux utilisateurs et aux équipements.",
        ),
        "groups": [
            {"title": t("Microsoft 365 y Google Workspace", "Microsoft 365 and Google Workspace", "Microsoft 365 et Google Workspace"), "items": [
                t("Usuarios, permisos, licencias y roles de administración", "Users, permissions, licenses and admin roles", "Utilisateurs, droits, licences et rôles d’administration"),
                t("Exchange Online: buzones compartidos y grupos de distribución dinámicos y estáticos", "Exchange Online: shared mailboxes and dynamic and static distribution groups", "Exchange Online : boîtes partagées et groupes de distribution dynamiques et statiques"),
                t("PowerShell con ExchangeOnlineManagement y filtros de destinatarios", "PowerShell with ExchangeOnlineManagement and recipient filters", "PowerShell avec ExchangeOnlineManagement et filtres de destinataires"),
                "Google Workspace", "Microsoft Teams",
            ]},
            {"title": t("Soporte", "Support", "Support"), "items": [
                t("Soporte de niveles 1 a 3 a usuarios y equipos", "Level 1 to 3 support for users and devices", "Support de niveaux 1 à 3 aux utilisateurs et aux équipements"),
                t("Reparación de hardware y cuidado de baterías de portátiles", "Hardware repair and laptop battery care", "Réparation de matériel et entretien des batteries de portables"),
                t("Reinstalaciones limpias, respuesta a malware y recuperación de archivos", "Clean reinstalls, malware response and file recovery", "Réinstallations propres, réponse aux logiciels malveillants et récupération de fichiers"),
                t("Inventario de activos, custodios y actas de entrega", "Asset inventory, custodians and handover forms", "Inventaire des actifs, détenteurs et procès-verbaux de remise"),
                t("Coordinación de proveedores y documentación técnica", "Vendor coordination and technical documentation", "Coordination des fournisseurs et documentation technique"),
            ]},
        ],
        "ev": ["microsoft-365", "inventario", "eq-soluciones"],
    },
    {
        "slug": "ia", "area": "tec",
        "title": t("Inteligencia artificial y datos", "Artificial intelligence and data", "Intelligence artificielle et données"),
        "intro": t(
            "Lo que llevo de CS50 AI y de la carrera de ciencia de datos e IA en ESPOL.",
            "What I have covered so far in CS50 AI and in the data science and AI degree at ESPOL.",
            "Ce que j’ai couvert jusqu’ici dans CS50 AI et dans le diplôme de science des données et IA à l’ESPOL.",
        ),
        "groups": [
            {"title": t("CS50 AI (en curso)", "CS50 AI (in progress)", "CS50 AI (en cours)"), "items": [
                t("Búsqueda: BFS, DFS, A* y minimax con poda alfa-beta", "Search: BFS, DFS, A* and minimax with alpha-beta pruning", "Recherche : BFS, DFS, A* et minimax avec élagage alpha-bêta"),
                t("Conocimiento y lógica en Python", "Knowledge and logic in Python", "Connaissances et logique en Python"),
            ]},
        ],
        "ev": ["cs50-ai", "espol"],
    },
    {
        "slug": "docencia", "area": "doc",
        "title": t("Docencia y tutoría", "Teaching and tutoring", "Enseignement et tutorat"),
        "intro": t(
            "Enseñar en persona a niños y adolescentes, y latín en línea, adaptando cada clase a cada estudiante.",
            "Teaching children and teenagers in person, and Latin online, adapting each class to each student.",
            "Enseigner sur place à des enfants et des adolescents, et le latin en ligne, en adaptant chaque cours à chaque élève.",
        ),
        "groups": [
            {"title": t("Con estudiantes", "With students", "Avec les élèves"), "items": [
                t("Acompañamiento a estudiantes con dificultades de aprendizaje", "Supporting students with learning difficulties", "Accompagnement d’élèves en difficulté d’apprentissage"),
                t("Apoyo a estudiantes adelantados", "Supporting advanced students", "Soutien d’élèves avancés"),
                t("Estrategias adaptadas a cada estudiante", "Strategies adapted to each student", "Stratégies adaptées à chaque élève"),
                t("Motivación y hábitos de estudio", "Motivation and study habits", "Motivation et méthodes de travail"),
            ]},
            {"title": t("Preparación de clases", "Lesson preparation", "Préparation des cours"), "items": [
                t("Material propio y textos originales", "My own materials and original texts", "Supports personnels et textes originaux"),
                t("Clases por videollamada, grabadas", "Recorded classes by video call", "Cours en visioconférence, enregistrés"),
                t("Sitio web del curso con horario y recursos", "A course website with schedule and resources", "Un site de cours avec horaire et ressources"),
            ]},
            {"title": t("Materias que he enseñado", "Subjects I have taught", "Matières enseignées"), "items": [
                t("Latín y griego antiguo", "Latin and Ancient Greek", "Latin et grec ancien"),
                t("Filosofía", "Philosophy", "Philosophie"),
                t("Lengua española y Lenguaje", "Spanish language", "Langue espagnole"),
                t("Matemáticas", "Mathematics", "Mathématiques"),
                t("Historia y Biología", "History and Biology", "Histoire et biologie"),
                t("Inglés y Francés", "English and French", "Anglais et français"),
            ]},
        ],
        "ev": ["centro-pilar", "latin", "st-aloysius", "shoreless-lake"],
    },
    {
        "slug": "humanidades", "area": "doc",
        "title": t("Humanidades clásicas y filosofía", "Classics and philosophy", "Lettres classiques et philosophie"),
        "intro": t(
            "Latín, griego antiguo y diez años de filosofía de escuela tomista, que sigo leyendo en las lenguas originales.",
            "Latin, Ancient Greek and ten years of Thomist philosophy, which I keep reading in the original languages.",
            "Latin, grec ancien et dix ans de philosophie d’école thomiste, que je continue de lire dans les langues originales.",
        ),
        "groups": [
            {"title": t("Lenguas clásicas", "Classical languages", "Langues anciennes"), "items": [
                t("Latín de nivel profesional, con pronunciación eclesiástica", "Professional-level Latin, with ecclesiastical pronunciation", "Latin de niveau professionnel, avec prononciation ecclésiastique"),
                t("Griego antiguo de lectura avanzada", "Advanced reading of Ancient Greek", "Lecture avancée du grec ancien"),
                t("Tres años de Filología Clásica", "Three years of Classical Philology", "Trois années de philologie classique"),
            ]},
            {"title": t("Filosofía", "Philosophy", "Philosophie"), "items": [
                t("Historia de la filosofía, de los presocráticos a Ortega y Gasset", "History of philosophy, from the Presocratics to Ortega y Gasset", "Histoire de la philosophie, des présocratiques à Ortega y Gasset"),
                t("Santo Tomás de Aquino y la Summa Theologiae en latín", "St Thomas Aquinas and the Summa Theologiae in Latin", "Saint Thomas d’Aquin et la Somme théologique en latin"),
                t("Étienne Gilson, leído en francés", "Étienne Gilson, read in French", "Étienne Gilson, lu en français"),
                t("San Agustín, De civitate Dei, en latín", "St Augustine, De civitate Dei, in Latin", "Saint Augustin, De civitate Dei, en latin"),
            ]},
        ],
        "ev": ["murcia", "filosofia", "latin", "shoreless-lake"],
    },
]

IDIOMAS = [
    {"slug": "espanol", "code": "es", "name": t("Español", "Spanish", "Espagnol"), "native": "Español",
     "level": t("Nativo", "Native", "Langue maternelle"),
     "skills": [t("Nativo", "Native", "Natif")] * 4,
     "evidence": [
         t("Lengua materna.", "Mother tongue.", "Langue maternelle."),
         t("Exámenes AP y SAT en español.", "AP and SAT exams in Spanish.", "Examens AP et SAT en espagnol."),
         t("Apoyo en Lengua Española a estudiantes adelantados en St Aloysius Catholic School (Estados Unidos).", "Spanish language support for advanced students at St Aloysius Catholic School (United States).", "Soutien en espagnol d’élèves avancés à St Aloysius Catholic School (États-Unis)."),
         t("Refuerzo de Lenguaje en el Centro Pilar Díaz de Dueñas.", "Spanish language tutoring at Centro Pilar Díaz de Dueñas.", "Soutien en langue espagnole au Centro Pilar Díaz de Dueñas."),
     ]},
    {"slug": "ingles", "code": "en", "name": t("Inglés", "English", "Anglais"), "native": "English",
     "level": t("Nativo o bilingüe", "Native or bilingual", "Natif ou bilingue"),
     "skills": [t("Nativo o bilingüe", "Native or bilingual", "Natif ou bilingue")] * 4,
     "evidence": [
         t("Toda la secundaria en un colegio estadounidense (Shoreless Lake School), en inglés.", "All of secondary school at an American school (Shoreless Lake School), in English.", "Tout le secondaire dans une école américaine (Shoreless Lake School), en anglais."),
         t("Exámenes AP y SAT en inglés.", "AP and SAT exams in English.", "Examens AP et SAT en anglais."),
         t("Trabajo en una escuela de Wisconsin, Estados Unidos.", "Work at a school in Wisconsin, United States.", "Travail dans une école du Wisconsin, aux États-Unis."),
         t("Cursos de Harvard, documentación y contribuciones de código en inglés.", "Harvard courses, documentation and code contributions in English.", "Cours de Harvard, documentation et contributions de code en anglais."),
         t("Refuerzo de Inglés en el Centro Pilar Díaz de Dueñas.", "English tutoring at Centro Pilar Díaz de Dueñas.", "Soutien en anglais au Centro Pilar Díaz de Dueñas."),
     ]},
    {"slug": "frances", "code": "fr", "name": t("Francés", "French", "Français"), "native": "Français",
     "level": t("C2 (sin certificado oficial)", "C2 (no official certificate)", "C2 (sans certificat officiel)"),
     "skills": [t("C2")] * 4,
     "evidence": [
         t("Exámenes AP y SAT en francés.", "AP and SAT exams in French.", "Examens AP et SAT en français."),
         t("Leo filosofía en francés: Étienne Gilson, Le Thomisme y L’Esprit de la philosophie médiévale.", "I read philosophy in French: Étienne Gilson, Le Thomisme and L’Esprit de la philosophie médiévale.", "Je lis de la philosophie en français : Étienne Gilson, Le Thomisme et L’Esprit de la philosophie médiévale."),
         t("Corrección en la traducción francesa de MDN Web Docs (en revisión).", "A fix in the French translation of MDN Web Docs (in review).", "Une correction dans la traduction française de MDN Web Docs (en relecture)."),
         t("Refuerzo de Francés en el Centro Pilar Díaz de Dueñas.", "French tutoring at Centro Pilar Díaz de Dueñas.", "Soutien en français au Centro Pilar Díaz de Dueñas."),
     ]},
    {"slug": "latin", "code": "la", "name": t("Latín", "Latin", "Latin"), "native": "Lingua Latina",
     "level": t("Profesional: lo enseño", "Professional: I teach it", "Professionnel : je l’enseigne"),
     "skills": [t("Profesional", "Professional", "Professionnel")] * 4,
     "evidence": [
         t("Profesor de latín en línea desde noviembre de 2024.", "Online Latin teacher since November 2024.", "Professeur de latin en ligne depuis novembre 2024."),
         t("Tres años de Filología Clásica en la Universidad de Murcia.", "Three years of Classical Philology at the University of Murcia.", "Trois années de philologie classique à l’Université de Murcie."),
         t("Leo en latín la Summa Theologiae de santo Tomás y el De civitate Dei de san Agustín, con el lexicón de Forcellini.", "I read St Thomas’s Summa Theologiae and St Augustine’s De civitate Dei in Latin, with Forcellini’s lexicon.", "Je lis en latin la Somme théologique de saint Thomas et le De civitate Dei de saint Augustin, avec le lexique de Forcellini."),
         t("Enseño la pronunciación del latín eclesiástico.", "I teach ecclesiastical Latin pronunciation.", "J’enseigne la prononciation du latin ecclésiastique."),
     ]},
    {"slug": "griego", "code": "grc", "name": t("Griego antiguo", "Ancient Greek", "Grec ancien"), "native": "Ἑλληνικὴ γλῶσσα",
     "level": t("Lectura avanzada", "Advanced reading", "Lecture avancée"),
     "skills": [None, None, t("Lectura avanzada", "Advanced reading", "Lecture avancée"), None],
     "evidence": [
         t("Tres años de Filología Clásica en la Universidad de Murcia.", "Three years of Classical Philology at the University of Murcia.", "Trois années de philologie classique à l’Université de Murcie."),
         t("Profesor de griego antiguo en Shoreless Lake School durante el curso 2022–2023. Hoy ya no lo enseño.", "Ancient Greek teacher at Shoreless Lake School in the 2022–2023 school year. I no longer teach it.", "Professeur de grec ancien à Shoreless Lake School pendant l’année 2022–2023. Je ne l’enseigne plus aujourd’hui."),
     ]},
    {"slug": "italiano", "code": "it", "name": t("Italiano", "Italian", "Italien"), "native": "Italiano",
     "level": t("Básico", "Basic", "Notions"),
     "skills": [t("Básico", "Basic", "Notions")] * 4,
     "evidence": [
         t("Tengo nacionalidad italiana.", "I hold Italian citizenship.", "J’ai la nationalité italienne."),
     ]},
]
