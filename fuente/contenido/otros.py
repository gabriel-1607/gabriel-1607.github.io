# -*- coding: utf-8 -*-
"""Portada, perfiles de docencia y tecnología, servicios, preguntas frecuentes,
cronología y cifras con su fuente."""
from .base import t

PORTADA = {
    "tagline": t("Docencia · Humanidades · Tecnología", "Teaching · Humanities · Technology", "Enseignement · Lettres · Technologie"),
    "h1_sub": t("Enseño latín y humanidades, y construyo y mantengo sistemas.",
                "I teach Latin and the humanities, and I build and run systems.",
                "J’enseigne le latin et les humanités, et je construis et fais tourner des systèmes."),
    "lead": t(
        "Soy profesor de latín y tutor académico, con tres años de Filología Clásica y diez de formación en filosofía. También soy ingeniero full-stack con Django y he estado a cargo de la red y la infraestructura de TI de una empresa con más de 70 usuarios. Este sitio reúne todo lo que he hecho, con el máximo detalle.",
        "I am a Latin teacher and academic tutor, with three years of Classical Philology and ten years of formation in philosophy. I am also a full-stack engineer working with Django, and I have been in charge of the network and IT infrastructure of a company with 70+ users. This site gathers everything I have done, in as much detail as possible.",
        "Je suis professeur de latin et tuteur, avec trois années de philologie classique et dix ans de formation en philosophie. Je suis aussi ingénieur full-stack avec Django, et j’ai été en charge du réseau et de l’infrastructure informatique d’une entreprise de plus de 70 utilisateurs. Ce site rassemble tout ce que j’ai fait, avec le plus de détail possible.",
    ),
    "featured": ["sep", "inventario", "mapa-red", "uptime-kuma", "mdn", "sitio-latin", "ambrosini-ballet"],
    "stats": [
        ("6", t("lenguas, entre ellas latín y griego antiguo", "languages, including Latin and Ancient Greek", "langues, dont le latin et le grec ancien")),
        ("2022", t("año en que empecé a enseñar", "the year I started teaching", "l’année où j’ai commencé à enseigner")),
        ("10", t("años de formación filosófica y doctrinal", "years of philosophical and doctrinal formation", "ans de formation philosophique et doctrinale")),
        ("150+", t("equipos de red en el mapa que hice", "network devices on the map I built", "équipements réseau sur la carte que j’ai réalisée")),
        ("228", t("equipos en el inventario que creé", "assets in the inventory I created", "équipements dans l’inventaire que j’ai créé")),
        ("2", t("contribuciones aceptadas en MDN Web Docs", "merged contributions to MDN Web Docs", "contributions fusionnées sur MDN Web Docs")),
    ],
}

DOCENCIA = {
    "lead": t(
        "Enseño latín en línea y acompaño a niños y adolescentes en el colegio. Me cuesta poco conectar con los estudiantes, motivarlos y adaptar cada clase a lo que necesita cada uno. Soy disciplinado, paciente y me importa su desarrollo académico y humano.",
        "I teach Latin online and support children and teenagers with school. I connect easily with students, keep them motivated and adapt each class to what each one needs. I am disciplined and patient, and I care about their academic and personal growth.",
        "J’enseigne le latin en ligne et j’accompagne des enfants et des adolescents dans leur scolarité. Je crée facilement le lien avec les élèves, je les motive et j’adapte chaque cours à ce dont chacun a besoin. Je suis rigoureux, patient et attaché à leur progression scolaire et humaine.",
    ),
    "subjects": [
        (t("Latín", "Latin", "Latin"), t("Gramática, pronunciación eclesiástica y lectura de autores", "Grammar, ecclesiastical pronunciation and reading authors", "Grammaire, prononciation ecclésiastique et lecture d’auteurs")),
        (t("Griego antiguo", "Ancient Greek", "Grec ancien"), t("Gramática, lectura y cultura clásica", "Grammar, reading and classical culture", "Grammaire, lecture et culture classique")),
        (t("Filosofía", "Philosophy", "Philosophie"), t("Clases en el Centro Pilar Díaz de Dueñas; formación tomista", "Classes at Centro Pilar Díaz de Dueñas; Thomist formation", "Cours au Centro Pilar Díaz de Dueñas ; formation thomiste")),
        (t("Lenguaje", "Spanish language", "Langue espagnole"), t("Refuerzo y apoyo a estudiantes adelantados", "Support and help for advanced students", "Soutien et accompagnement d’élèves avancés")),
        (t("Matemáticas", "Mathematics", "Mathématiques"), t("Refuerzo individual", "One-to-one support", "Soutien individuel")),
        (t("Inglés y Francés", "English and French", "Anglais et français"), t("Refuerzo; nivel nativo en inglés y C2 en francés", "Support; native English and C2 French", "Soutien ; anglais natif et français C2")),
        (t("Historia y Biología", "History and Biology", "Histoire et biologie"), t("Refuerzo", "Support", "Soutien")),
        (t("Programación", "Programming", "Programmation"), t("Python, Django, JavaScript y SQL, con certificado de Harvard", "Python, Django, JavaScript and SQL, with a Harvard certificate", "Python, Django, JavaScript et SQL, avec un certificat de Harvard")),
    ],
    "approach": [
        t("Empiezo desde el nivel que trae cada estudiante, aunque sea desde cero.", "I start from whatever level each student brings, even from zero.", "Je pars du niveau de chaque élève, même s’il part de zéro."),
        t("Adapto la estrategia a cada estudiante, sobre todo si tiene dificultades de aprendizaje.", "I adapt the strategy to each student, especially when they have learning difficulties.", "J’adapte la stratégie à chaque élève, surtout en cas de difficultés d’apprentissage."),
        t("Preparo mi propio material y trabajo con textos originales.", "I prepare my own materials and work with original texts.", "Je prépare mes propres supports et travaille avec des textes originaux."),
        t("Cuido la motivación y los hábitos de estudio, no solo la materia.", "I look after motivation and study habits, not just the subject.", "Je soigne la motivation et les méthodes de travail, pas seulement la matière."),
        t("En línea, grabo las clases y dejo los recursos de cada sesión en un solo sitio.", "Online, I record the classes and keep each session’s resources in one place.", "En ligne, j’enregistre les cours et je regroupe les ressources de chaque séance au même endroit."),
    ],
}

TECNOLOGIA = {
    "lead": t(
        "Trabajo en todas las etapas de una aplicación web: la red sobre la que corre, los servidores que la alojan, la aplicación en sí, del modelo de datos a la interfaz, su despliegue y sus pruebas, y su mantenimiento diario con monitoreo, respaldos y correcciones. Conocer toda la cadena me ayuda a ver dónde está cada problema: en un radioenlace, en un servidor o en una línea de código. Documento cada paso para que otra persona pueda seguir el trabajo.",
        "I work on every stage of a web application’s life: the network it runs on, the servers that host it, the app itself, from the data model to the interface, its deployment and tests, and its day-to-day maintenance with monitoring, backups and fixes. Knowing the whole chain helps me see where each problem is: a radio link, a server or a line of code. I document each step so someone else can pick up the work.",
        "J’interviens à chaque étape de la vie d’une application web : le réseau sur lequel elle tourne, les serveurs qui l’hébergent, l’application elle-même, du modèle de données à l’interface, son déploiement et ses tests, et sa maintenance au quotidien avec supervision, sauvegardes et corrections. Connaître toute la chaîne m’aide à voir où se trouve chaque problème : une liaison radio, un serveur ou une ligne de code. Je documente chaque étape pour que quelqu’un d’autre puisse reprendre le travail.",
    ),
    "stacks": [
        (t("Django + PostgreSQL en Railway", "Django + PostgreSQL on Railway", "Django + PostgreSQL sur Railway"), t("Mi stack para aplicaciones con backend propio, como SEP.", "My stack for apps with their own back end, like SEP.", "Ma pile pour les applications avec leur propre back-end, comme SEP.")),
        (t("GitHub Pages + Supabase", "GitHub Pages + Supabase", "GitHub Pages + Supabase"), t("Frontend en JavaScript y todo el backend en Supabase (PostgreSQL, autenticación, Row Level Security, funciones y almacenamiento). Es el stack del inventario y del mapa de la red.", "A JavaScript front end with the whole back end in Supabase (PostgreSQL, authentication, Row Level Security, functions and storage). It is the stack behind the inventory and the network map.", "Un front-end JavaScript avec tout le back-end dans Supabase (PostgreSQL, authentification, Row Level Security, fonctions et stockage). C’est la pile de l’inventaire et de la carte du réseau.")),
        (t("Ubuntu Server + Docker", "Ubuntu Server + Docker", "Ubuntu Server + Docker"), t("Servicios propios administrados por SSH, como el monitoreo con Uptime Kuma.", "Self-hosted services managed over SSH, like the Uptime Kuma monitoring.", "Services auto-hébergés administrés en SSH, comme la supervision avec Uptime Kuma.")),
        (t("Redes de campo", "Field networks", "Réseaux de terrain"), t("Radioenlaces Cambium, MikroTik y Ubiquiti, Wi-Fi, VLAN y firewall.", "Cambium, MikroTik and Ubiquiti radio links, Wi-Fi, VLANs and a firewall.", "Liaisons radio Cambium, MikroTik et Ubiquiti, Wi-Fi, VLAN et pare-feu.")),
    ],
}

SERVICIOS = [
    {"title": t("Desarrollo de aplicaciones web", "Web application development", "Développement d’applications web"),
     "text": t("Aplicaciones a medida con Django, interfaces que no recargan la página y pruebas automatizadas, desde el modelo de datos hasta el despliegue.",
               "Custom applications with Django, interfaces that don’t reload the page and automated tests, from the data model to deployment.",
               "Applications sur mesure avec Django, interfaces sans rechargement de page et tests automatisés, du modèle de données au déploiement."),
     "items": [t("Modelado de datos y arquitectura en Django", "Data modeling and architecture in Django", "Modélisation des données et architecture Django"),
               t("Interfaces dinámicas con AJAX", "Dynamic interfaces with AJAX", "Interfaces dynamiques avec AJAX"),
               t("Pruebas automatizadas para un mantenimiento confiable", "Automated tests for reliable maintenance", "Tests automatisés pour une maintenance fiable")]},
    {"title": t("Desarrollo de páginas web", "Website development", "Développement de sites web"),
     "text": t("Páginas adaptables a todos los tamaños de pantalla, con diseño cuidado y animaciones que no sacrifican el rendimiento.",
               "Pages that adapt to every screen size, with careful design and animations that don’t hurt performance.",
               "Des pages adaptées à toutes les tailles d’écran, avec un design soigné et des animations qui ne pénalisent pas les performances."),
     "items": [t("Diseño adaptable: celulares, tabletas, escritorio y TV", "Responsive design: phones, tablets, desktop and TV", "Design adaptatif : mobiles, tablettes, ordinateurs et TV"),
               t("Animaciones e interacciones cuidadas", "Careful animations and interactions", "Animations et interactions soignées"),
               t("HTML semántico y accesible desde la base", "Semantic, accessible HTML from the ground up", "HTML sémantique et accessible dès le départ")]},
    {"title": t("Clases de latín en línea", "Online Latin lessons", "Cours de latin en ligne"),
     "text": t("Gramática y lectura de textos clásicos, para principiantes y avanzados, con material propio.",
               "Grammar and reading of classical texts, for beginners and advanced students, with my own materials.",
               "Grammaire et lecture de textes classiques, pour débutants et avancés, avec mes propres supports."),
     "items": [t("Clases particulares por videollamada", "Private lessons by video call", "Cours particuliers en visioconférence"),
               t("Material propio y textos originales, a tu ritmo", "My own materials and original texts, at your pace", "Supports personnels et textes originaux, à votre rythme"),
               t("Desde el alfabeto hasta los autores clásicos", "From the alphabet to the classical authors", "De l’alphabet aux auteurs classiques")]},
]

FAQ = [
    (t("¿Trabajas con clientes fuera de Ecuador?", "Do you work with clients outside Ecuador?", "Travaillez-vous avec des clients hors d’Équateur ?"),
     t("Sí. Como el trabajo es remoto, puedo colaborar con clientes de cualquier país; toda la comunicación y el seguimiento se hacen en línea, en español, inglés o francés.",
       "Yes. Since the work is remote, I can work with clients in any country; all communication and follow-up happen online, in Spanish, English or French.",
       "Oui. Le travail étant à distance, je peux collaborer avec des clients de tout pays ; toute la communication et le suivi se font en ligne, en espagnol, en anglais ou en français.")),
    (t("¿Cómo es el proceso para un proyecto de desarrollo web?", "What is the process for a web development project?", "Comment se déroule un projet de développement web ?"),
     t("Empezamos por entender el objetivo y el alcance. Luego defino el modelo de datos y la arquitectura, construyo por etapas con pruebas automatizadas cuando aplica y entrego con la documentación necesaria para el mantenimiento.",
       "We start by understanding the goal and the scope. Then I define the data model and the architecture, build in stages with automated tests where they apply, and deliver with the documentation needed for maintenance.",
       "Nous commençons par comprendre l’objectif et le périmètre. Ensuite je définis le modèle de données et l’architecture, je construis par étapes avec des tests automatisés quand c’est pertinent et je livre avec la documentation nécessaire à la maintenance.")),
    (t("¿Qué incluye el servicio de páginas web?", "What does the website service include?", "Que comprend le service de sites web ?"),
     t("Maquetación adaptable a celulares, tabletas y escritorio, animaciones que no afectan el rendimiento y accesibilidad básica: navegación con teclado, buen contraste de color y HTML semántico.",
       "A layout that adapts to phones, tablets and desktops, animations that don’t affect performance, and basic accessibility: keyboard navigation, good color contrast and semantic HTML.",
       "Une mise en page adaptée aux mobiles, tablettes et ordinateurs, des animations sans impact sur les performances et une accessibilité de base : navigation au clavier, bon contraste des couleurs et HTML sémantique.")),
    (t("¿Cómo son las clases de latín en línea?", "What are the online Latin lessons like?", "Comment se passent les cours de latin en ligne ?"),
     t("Son clases por videollamada, con material propio y textos originales. Empezamos desde el nivel que tengas, incluso desde cero, y avanzamos a tu ritmo hacia la lectura de autores clásicos.",
       "They are video-call lessons with my own materials and original texts. We start from your level, even from zero, and move at your pace toward reading classical authors.",
       "Ce sont des cours en visioconférence, avec mes propres supports et des textes originaux. Nous partons de votre niveau, même de zéro, et avançons à votre rythme vers la lecture des auteurs classiques.")),
    (t("¿Cuánto tarda un proyecto típico?", "How long does a typical project take?", "Combien de temps dure un projet type ?"),
     t("Depende del alcance. Un sitio informativo puede llevar de una a tres semanas; una aplicación con backend, base de datos y autenticación suele llevar más. Doy una estimación concreta después de la primera conversación.",
       "It depends on the scope. An informational site can take one to three weeks; an application with a back end, a database and authentication usually takes longer. I give a concrete estimate after our first conversation.",
       "Cela dépend du périmètre. Un site vitrine peut prendre d’une à trois semaines ; une application avec back-end, base de données et authentification prend généralement plus. Je donne une estimation concrète après notre premier échange.")),
]

# Cronología: (fecha AAAA o AAAA-MM o AAAA-MM-DD, área, título, texto, enlace a ficha opcional ("tipo", slug))
CRONOLOGIA = [
    ("2013-09", "edu", t("Empiezo la secundaria estadounidense en Shoreless Lake School", "I start American secondary school at Shoreless Lake School", "Je commence le secondaire américain à Shoreless Lake School"), t("Murcia, España. En inglés.", "Murcia, Spain. In English.", "Murcie, Espagne. En anglais."), ("edu", "shoreless-lake")),
    ("2013", "hum", t("Empiezo la formación filosófica y doctrinal", "I start philosophical and doctrinal formation", "Je commence la formation philosophique et doctrinale"), t("Sociedad Jesucristo Sacerdote, Murcia. Durará diez años.", "Sociedad Jesucristo Sacerdote, Murcia. It will last ten years.", "Sociedad Jesucristo Sacerdote, Murcie. Elle durera dix ans."), ("edu", "filosofia")),
    ("2020-05", "edu", t("Termino el bachillerato estadounidense", "I finish my American high school diploma", "J’obtiens mon diplôme d’études secondaires américain"), t("Con exámenes AP y SAT en inglés, español y francés.", "With AP and SAT exams in English, Spanish and French.", "Avec des examens AP et SAT en anglais, en espagnol et en français."), ("edu", "shoreless-lake")),
    ("2020-09", "hum", t("Empiezo Filología Clásica en la Universidad de Murcia", "I start Classical Philology at the University of Murcia", "Je commence la philologie classique à l’Université de Murcie"), None, ("edu", "murcia")),
    ("2022-09", "doc", t("Profesor de griego antiguo en Shoreless Lake School", "Ancient Greek teacher at Shoreless Lake School", "Professeur de grec ancien à Shoreless Lake School"), t("Un curso escolar completo, hasta mayo de 2023.", "A full school year, until May 2023.", "Une année scolaire complète, jusqu’en mai 2023."), ("exp", "shoreless-lake")),
    ("2023-05", "hum", t("Termino el tercer año de Filología Clásica", "I finish my third year of Classical Philology", "Je termine ma troisième année de philologie classique"), t("Con el trabajo de fin de grado empezado; falta un año.", "With my final thesis started; one year left.", "Avec le mémoire commencé ; il reste une année."), ("edu", "murcia")),
    ("2023", "hum", t("Termino diez años de formación filosófica y doctrinal", "I finish ten years of philosophical and doctrinal formation", "Je termine dix ans de formation philosophique et doctrinale"), t("Sigo formándome por mi cuenta.", "I keep studying on my own.", "Je poursuis ma formation par moi-même."), ("edu", "filosofia")),
    ("2024", "doc", t("Apoyo académico en St Aloysius Catholic School", "Academic support at St Aloysius Catholic School", "Soutien scolaire à St Aloysius Catholic School"), t("Wisconsin, Estados Unidos. Lengua Española y Matemáticas.", "Wisconsin, United States. Spanish and Mathematics.", "Wisconsin, États-Unis. Espagnol et mathématiques."), ("exp", "st-aloysius")),
    ("2024-09", "doc", t("Asistente pedagógico y tutor en el Centro Pilar Díaz de Dueñas", "Teaching assistant and tutor at Centro Pilar Díaz de Dueñas", "Assistant pédagogique et tuteur au Centro Pilar Díaz de Dueñas"), t("Guayaquil. Sigo ahí.", "Guayaquil. Still there.", "Guayaquil. J’y suis toujours."), ("exp", "centro-pilar")),
    ("2024-10", "edu", t("Empiezo CS50x de Harvard", "I start Harvard’s CS50x", "Je commence CS50x de Harvard"), None, ("edu", "harvard")),
    ("2024-11", "doc", t("Empiezo a dar cursos de latín en línea", "I start teaching Latin courses online", "Je commence à donner des cours de latin en ligne"), None, ("exp", "latin")),
    ("2025-02", "tec", t("Certificado verificado de CS50x y proyecto Ambrosini Ballet", "CS50x verified certificate and the Ambrosini Ballet project", "Certificat vérifié CS50x et projet Ambrosini Ballet"), None, ("proj", "ambrosini-ballet")),
    ("2025-03", "edu", t("Empiezo CS50W, programación web con Python y JavaScript", "I start CS50W, web programming with Python and JavaScript", "Je commence CS50W, programmation web avec Python et JavaScript"), None, ("edu", "harvard")),
    ("2025-07", "tec", t("Empiezo SEP, mi proyecto final de CS50W", "I start SEP, my CS50W final project", "Je commence SEP, mon projet final de CS50W"), None, ("proj", "sep")),
    ("2026-01", "tec", t("Aceptan mi corrección en MDN Web Docs", "My fix is merged into MDN Web Docs", "Ma correction est fusionnée dans MDN Web Docs"), t("mdn/content #42890. Ese mes también propongo una corrección en la documentación de CPython.", "mdn/content #42890. That month I also propose a fix to the CPython documentation.", "mdn/content #42890. Le même mois, je propose aussi une correction de la documentation de CPython."), ("proj", "mdn")),
    ("2026-01", "doc", t("Publico el sitio de mi curso de latín", "I publish my Latin course website", "Je publie le site de mon cours de latin"), None, ("proj", "sitio-latin")),
    ("2026-03", "edu", t("Professional Certificate de HarvardX y entrada en ESPOL", "HarvardX Professional Certificate and start at ESPOL", "Professional Certificate HarvardX et entrée à l’ESPOL"), t("Empiezo Ingeniería en Ciencia de Datos e Inteligencia Artificial.", "I start the Data Science and Artificial Intelligence Engineering degree.", "Je commence le diplôme d’ingénieur en science des données et IA."), ("edu", "espol")),
    ("2026-04", "edu", t("Empiezo CS50 AI", "I start CS50 AI", "Je commence CS50 AI"), None, ("edu", "cs50-ai")),
    ("2026-06", "tec", t("Entro en EQ Soluciones, a cargo de la red y la TI de Lukmar", "I join EQ Solutions, in charge of Lukmar’s network and IT", "J’entre chez EQ Solutions, en charge du réseau et de l’informatique de Lukmar"), None, ("exp", "eq-soluciones")),
    ("2026-11", "tec", t("Monitoreo con Uptime Kuma y único encargado de TI en la finca", "Uptime Kuma monitoring, and sole person in charge of IT at the farm", "Supervision avec Uptime Kuma, et seul en charge de l’informatique sur l’exploitation"), t("Ese mes también aceptan mi corrección en la traducción al chino de MDN.", "That month my fix to MDN’s Chinese translation is also merged.", "Le même mois, ma correction de la traduction chinoise de MDN est aussi fusionnée."), ("proj", "uptime-kuma")),
    ("2026-12", "tec", t("Plan de traslado del data center e informe de salida", "Data center move plan and exit report", "Plan de déménagement du data center et rapport de départ"), t("Primera etapa del traslado el 7 de diciembre; termina mi etapa en EQ Soluciones.", "First stage of the move on 7 December; my time at EQ Solutions ends.", "Première étape du déménagement le 7 décembre ; fin de mon passage chez EQ Solutions."), ("proj", "data-center")),
]

# Cifras con su fuente
CIFRAS = [
    ("70+", t("usuarios atendidos en la finca", "users supported at the farm", "utilisateurs accompagnés sur l’exploitation"), t("Informe de salida, 9/12/2026", "Exit report, 9 Dec 2026", "Rapport de départ, 9/12/2026")),
    ("250+", t("equipos de tecnología en la finca", "technology assets at the farm", "équipements informatiques sur l’exploitation"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("150+", t("equipos de red", "network devices", "équipements réseau"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("25+", t("ubicaciones de red unidas por radioenlace", "network sites linked by radio", "sites réseau reliés par radio"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("30+", t("radioenlaces punto a punto", "point-to-point radio links", "liaisons radio point à point"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("68", t("computadoras: 52 portátiles y 16 de escritorio", "computers: 52 laptops and 16 desktops", "ordinateurs : 52 portables et 16 fixes"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("~40", t("solicitudes de soporte al mes", "support requests a month", "demandes de support par mois"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("12", t("plataformas y servicios administrados", "platforms and services administered", "plateformes et services administrés"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("139 / 57", t("cuentas de Microsoft 365 / con licencia", "Microsoft 365 accounts / licensed", "comptes Microsoft 365 / sous licence"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("23", t("usuarios de Google Workspace", "Google Workspace users", "utilisateurs Google Workspace"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("228", t("equipos en el inventario de TI", "assets in the IT inventory", "équipements dans l’inventaire informatique"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("10 → 2 min", t("tiempo de cada acta de entrega", "time per handover form", "durée de chaque procès-verbal de remise"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("~5 h", t("ahorradas al mes en inventario y reportes", "saved a month on inventory and reporting", "gagnées par mois sur l’inventaire et les rapports"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("7", t("equipos sin custodio encontrados", "assets with no custodian found", "équipements sans détenteur révélés"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("~300", t("equipos de energía en el mapa eléctrico", "power devices on the electrical map", "équipements d’énergie sur la carte électrique"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("10 → 40 Mbps", t("caudal de los enlaces realineados", "throughput of the realigned links", "débit des liaisons réalignées"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("5+", t("equipos reparados o renovados en la finca", "devices repaired or renewed on site", "appareils réparés ou remis à neuf sur place"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("5", t("licencias de Microsoft 365 liberadas", "Microsoft 365 licenses freed", "licences Microsoft 365 libérées"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("30+", t("usuarios en el grupo de distribución dinámico", "users in the dynamic distribution group", "utilisateurs dans le groupe de distribution dynamique"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("4", t("ubicaciones con la red ampliada o renovada", "sites where the network was expanded or renewed", "sites où le réseau a été étendu ou renouvelé"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("4 + 7", t("empresas proveedoras coordinadas + otros proveedores", "vendor companies coordinated + other vendors", "entreprises prestataires coordonnées + autres fournisseurs"), t("Informe de salida", "Exit report", "Rapport de départ")),
    ("50+ / 15+", t("radioenlaces / cámaras vigilados por Uptime Kuma", "radio links / cameras monitored by Uptime Kuma", "liaisons radio / caméras supervisées par Uptime Kuma"), t("Dato de Gabriel, diciembre de 2026", "Gabriel’s figure, December 2026", "Donnée de Gabriel, décembre 2026")),
    ("2", t("meses para hacer el mapa de la red", "months to build the network map", "mois pour réaliser la carte du réseau"), t("CV, 2026", "Résumé, 2026", "CV, 2026")),
    ("10+", t("usuarios de prueba de SEP", "SEP test users", "utilisateurs de test de SEP"), t("CV, 2026", "Résumé, 2026", "CV, 2026")),
    ("3,5", t("años que llevaba el error corregido en MDN", "years the fixed MDN bug had been there", "années de présence de l’erreur corrigée sur MDN"), t("LinkedIn y GitHub", "LinkedIn and GitHub", "LinkedIn et GitHub")),
]
