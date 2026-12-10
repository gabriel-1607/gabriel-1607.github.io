# -*- coding: utf-8 -*-
"""Formación: estudios, certificados, formación filosófica y doctrinal, y lecturas.

Campos: slug, area ("tec" o "hum"), inst, program, place, start, end, status,
summary, sections [{title, items|text}], credentials [(etiqueta, id o url)], links.
"""
from .base import t

FORMACION = [
    {
        "slug": "espol",
        "area": "tec",
        "inst": t("ESPOL · Escuela Superior Politécnica del Litoral", "ESPOL · Escuela Superior Politécnica del Litoral", "ESPOL · Escuela Superior Politécnica del Litoral"),
        "program": t("Ingeniería en Ciencia de Datos e Inteligencia Artificial", "Data Science and Artificial Intelligence Engineering", "Ingénierie en science des données et intelligence artificielle"),
        "place": t("Guayaquil, Ecuador · modalidad virtual", "Guayaquil, Ecuador · online", "Guayaquil, Équateur · à distance"),
        "start": "2026-03", "end": "2030-02",
        "status": t("En curso (fin previsto: febrero de 2030)", "In progress (expected end: February 2030)", "En cours (fin prévue : février 2030)"),
        "summary": t(
            "Carrera de ingeniería en ciencia de datos e inteligencia artificial, en modalidad virtual. Intento convalidar el mayor número posible de créditos con mis cursos y conocimientos previos.",
            "An engineering degree in data science and artificial intelligence, taken online. I am trying to get as many credits as possible recognized from my previous courses and knowledge.",
            "Un diplôme d’ingénieur en science des données et intelligence artificielle, suivi à distance. J’essaie de faire reconnaître le plus de crédits possible grâce à mes cours et connaissances antérieurs.",
        ),
        "sections": [
            {"title": t("Proyectos del curso", "Course projects", "Projets de cours"), "items": [
                t("Curso INDG1801: prototipo en HTML con el equipo de estudiantes «Espartanos».", "Course INDG1801: an HTML prototype with the student team “Espartanos”.", "Cours INDG1801 : prototype en HTML avec l’équipe d’étudiants « Espartanos »."),
            ]},
        ],
    },
    {
        "slug": "harvard",
        "area": "tec",
        "inst": t("Harvard University · HarvardX (edX)", "Harvard University · HarvardX (edX)", "Harvard University · HarvardX (edX)"),
        "program": t("Professional Certificate in Computer Science for Web Programming", "Professional Certificate in Computer Science for Web Programming", "Professional Certificate in Computer Science for Web Programming"),
        "place": t("En línea", "Online", "En ligne"),
        "start": "2024-10", "end": "2026-03",
        "status": t("Certificado profesional obtenido en marzo de 2026", "Professional certificate earned in March 2026", "Certificat professionnel obtenu en mars 2026"),
        "summary": t(
            "Certificado profesional de HarvardX que une dos cursos: CS50x, introducción a las ciencias de la computación, y CS50W, programación web con Python y JavaScript.",
            "A HarvardX professional certificate that combines two courses: CS50x, an introduction to computer science, and CS50W, web programming with Python and JavaScript.",
            "Un certificat professionnel HarvardX qui réunit deux cours : CS50x, introduction à l’informatique, et CS50W, programmation web avec Python et JavaScript.",
        ),
        "sections": [
            {"title": t("CS50x · Introducción a las ciencias de la computación (oct. 2024 – feb. 2025)", "CS50x · Introduction to Computer Science (Oct 2024 – Feb 2025)", "CS50x · Introduction à l’informatique (oct. 2024 – févr. 2025)"), "items": [
                t("Lenguajes: C, Python, SQL, HTML, CSS y JavaScript.", "Languages: C, Python, SQL, HTML, CSS and JavaScript.", "Langages : C, Python, SQL, HTML, CSS et JavaScript."),
                t("C a bajo nivel: punteros, memoria dinámica, estructuras de datos (listas enlazadas, tablas hash) y archivos.", "Low-level C: pointers, dynamic memory, data structures (linked lists, hash tables) and files.", "C bas niveau : pointeurs, mémoire dynamique, structures de données (listes chaînées, tables de hachage) et fichiers."),
                t("Ejercicio Speller: corrector ortográfico en C con una tabla hash y un diccionario de más de 140 000 palabras.", "Speller problem set: a spell checker in C with a hash table and a dictionary of more than 140,000 words.", "Exercice Speller : correcteur orthographique en C avec une table de hachage et un dictionnaire de plus de 140 000 mots."),
                t("Proyecto final: Ambrosini Ballet, aplicación en Flask para los estudiantes y los pagos de una academia de ballet.", "Final project: Ambrosini Ballet, a Flask app for the students and payments of a ballet school.", "Projet final : Ambrosini Ballet, une application Flask pour les élèves et les paiements d’une école de ballet."),
                t("Certificado verificado de edX en febrero de 2025.", "edX verified certificate in February 2025.", "Certificat vérifié edX en février 2025."),
            ]},
            {"title": t("CS50W · Programación web con Python y JavaScript (mar. 2025 – mar. 2026)", "CS50W · Web Programming with Python and JavaScript (Mar 2025 – Mar 2026)", "CS50W · Programmation web avec Python et JavaScript (mars 2025 – mars 2026)"), "items": [
                t("Django, JavaScript, SQL, APIs y pruebas con unittest y Selenium.", "Django, JavaScript, SQL, APIs and testing with unittest and Selenium.", "Django, JavaScript, SQL, API et tests avec unittest et Selenium."),
                t("Proyectos del curso: Search, Wiki, Commerce, Mail y Network.", "Course projects: Search, Wiki, Commerce, Mail and Network.", "Projets du cours : Search, Wiki, Commerce, Mail et Network."),
                t("Proyecto final: SEP, plataforma en Django para que una comunidad decida con propuestas, debates y encuestas; desplegada en Railway.", "Final project: SEP, a Django platform where a community decides through proposals, debates and polls; deployed on Railway.", "Projet final : SEP, une plateforme Django où une communauté décide par propositions, débats et sondages ; déployée sur Railway."),
                t("Competencias del certificado: Django, JavaScript, Selenium, pruebas, Bootstrap, Git, GitHub y despliegue.", "Skills on the certificate: Django, JavaScript, Selenium, testing, Bootstrap, Git, GitHub and deployment.", "Compétences du certificat : Django, JavaScript, Selenium, tests, Bootstrap, Git, GitHub et déploiement."),
            ]},
        ],
        "credentials": [
            (t("Professional Certificate (marzo de 2026)", "Professional Certificate (March 2026)", "Professional Certificate (mars 2026)"), "6b9989ce37c74e5b80ab55f8251d665a"),
            (t("CS50x, certificado verificado (febrero de 2025)", "CS50x verified certificate (February 2025)", "CS50x, certificat vérifié (février 2025)"), "2a2d5294de6746758705a76814cfc40e"),
        ],
    },
    {
        "slug": "cs50-ai",
        "area": "tec",
        "inst": t("Harvard University · HarvardX (edX)", "Harvard University · HarvardX (edX)", "Harvard University · HarvardX (edX)"),
        "program": t("CS50’s Introduction to Artificial Intelligence with Python", "CS50’s Introduction to Artificial Intelligence with Python", "CS50’s Introduction to Artificial Intelligence with Python"),
        "place": t("En línea", "Online", "En ligne"),
        "start": "2026-04", "end": "2026-12",
        "status": t("En curso", "In progress", "En cours"),
        "summary": t(
            "Curso de inteligencia artificial con Python. Ya trabajé algoritmos de búsqueda y lógica.",
            "An artificial intelligence course in Python. I have already worked through search algorithms and logic.",
            "Un cours d’intelligence artificielle en Python. J’ai déjà travaillé les algorithmes de recherche et la logique.",
        ),
        "sections": [
            {"title": t("Hecho hasta ahora", "Done so far", "Fait jusqu’ici"), "items": [
                t("Algoritmos de búsqueda: BFS, DFS, A* y minimax con poda alfa-beta.", "Search algorithms: BFS, DFS, A* and minimax with alpha-beta pruning.", "Algorithmes de recherche : BFS, DFS, A* et minimax avec élagage alpha-bêta."),
                t("Representación del conocimiento y lógica en Python.", "Knowledge representation and logic in Python.", "Représentation des connaissances et logique en Python."),
            ]},
            {"title": t("Temario del curso", "Course syllabus", "Programme du cours"), "items": [
                t("Búsqueda, conocimiento, incertidumbre, optimización, aprendizaje automático, redes neuronales y lenguaje.", "Search, knowledge, uncertainty, optimization, machine learning, neural networks and language.", "Recherche, connaissances, incertitude, optimisation, apprentissage automatique, réseaux de neurones et langage."),
            ]},
        ],
    },
    {
        "slug": "murcia",
        "area": "hum",
        "inst": t("Universidad de Murcia", "University of Murcia", "Université de Murcie"),
        "program": t("Grado en Filología Clásica", "Bachelor’s degree in Classical Philology", "Licence de philologie classique"),
        "place": t("Murcia, España", "Murcia, Spain", "Murcie, Espagne"),
        "start": "2020-09", "end": "2023-05",
        "status": t("Tres de cuatro años cursados; trabajo de fin de grado empezado; falta un año", "Three of four years completed; final thesis started; one year left", "Trois années sur quatre suivies ; mémoire de fin d’études commencé ; il reste une année"),
        "summary": t(
            "Tres años de Filología Clásica: latín, griego antiguo y su literatura. Sigo profundizando en las dos lenguas por mi cuenta y las uso a diario para enseñar y para leer.",
            "Three years of Classical Philology: Latin, Ancient Greek and their literature. I keep going deeper into both languages on my own and use them every day to teach and to read.",
            "Trois années de philologie classique : latin, grec ancien et leur littérature. Je continue d’approfondir les deux langues par moi-même et je m’en sers chaque jour pour enseigner et pour lire.",
        ),
        "sections": [
            {"title": t("Qué me dejó", "What it gave me", "Ce que j’en retiens"), "items": [
                t("Latín de nivel profesional, que hoy enseño.", "Professional-level Latin, which I now teach.", "Un latin de niveau professionnel, que j’enseigne aujourd’hui."),
                t("Griego antiguo de lectura avanzada, que enseñé en Shoreless Lake School.", "Advanced reading of Ancient Greek, which I taught at Shoreless Lake School.", "Une lecture avancée du grec ancien, que j’ai enseigné à Shoreless Lake School."),
            ]},
        ],
    },
    {
        "slug": "filosofia",
        "area": "hum",
        "inst": t("Sociedad Jesucristo Sacerdote", "Sociedad Jesucristo Sacerdote", "Sociedad Jesucristo Sacerdote"),
        "program": t("Formación filosófica y doctrinal", "Philosophical and doctrinal formation", "Formation philosophique et doctrinale"),
        "place": t("Murcia, España", "Murcia, Spain", "Murcie, Espagne"),
        "start": "2013", "end": "2023",
        "status": t("Diez años de formación continua; sigo formándome por mi cuenta", "Ten years of continuous formation; I keep studying on my own", "Dix ans de formation continue ; je poursuis ma formation par moi-même"),
        "summary": t(
            "Diez años de formación en filosofía y doctrina católica, de escuela tomista, con varias horas semanales de charlas y lecturas. Me formaron el padre Pedro Javier Moya y el padre Juan Andrés Jorge García-Reyes.",
            "Ten years of formation in philosophy and Catholic doctrine, in the Thomist school, with several hours a week of talks and reading. I was trained by Fr. Pedro Javier Moya and Fr. Juan Andrés Jorge García-Reyes.",
            "Dix ans de formation en philosophie et en doctrine catholique, d’école thomiste, avec plusieurs heures par semaine de conférences et de lectures. J’ai été formé par le père Pedro Javier Moya et le père Juan Andrés Jorge García-Reyes.",
        ),
        "sections": [
            {"title": t("Historia de la filosofía", "History of philosophy", "Histoire de la philosophie"), "items": [
                t("Recorrido completo, autor por autor, de los presocráticos a la filosofía contemporánea, hasta Ortega y Gasset.", "A complete survey, author by author, from the Presocratics to contemporary philosophy, up to Ortega y Gasset.", "Un parcours complet, auteur par auteur, des présocratiques à la philosophie contemporaine, jusqu’à Ortega y Gasset."),
                t("Lectura de varias historias de la filosofía.", "Reading of several histories of philosophy.", "Lecture de plusieurs histoires de la philosophie."),
            ]},
            {"title": t("Escuela tomista", "Thomist school", "École thomiste"), "items": [
                t("Santo Tomás de Aquino como autor principal.", "St Thomas Aquinas as the main author.", "Saint Thomas d’Aquin comme auteur principal."),
                t("Lectura directa de la Summa Theologiae en latín, que sigo haciendo.", "Direct reading of the Summa Theologiae in Latin, which I still do.", "Lecture directe de la Somme théologique en latin, que je poursuis."),
                t("Étienne Gilson como guía, leído en francés: Le Thomisme y L’Esprit de la philosophie médiévale.", "Étienne Gilson as a guide, read in French: Le Thomisme and L’Esprit de la philosophie médiévale.", "Étienne Gilson comme guide, lu en français : Le Thomisme et L’Esprit de la philosophie médiévale."),
            ]},
            {"title": t("Cómo era la formación", "How the formation worked", "Comment se déroulait la formation"), "items": [
                t("Formación continua de varias horas a la semana durante diez años.", "Continuous formation of several hours a week for ten years.", "Une formation continue de plusieurs heures par semaine pendant dix ans."),
                t("Charlas y lectura de varios libros.", "Talks and the reading of several books.", "Des conférences et la lecture de plusieurs ouvrages."),
                t("Formadores: P. Pedro Javier Moya y P. Juan Andrés Jorge García-Reyes.", "Formators: Fr. Pedro Javier Moya and Fr. Juan Andrés Jorge García-Reyes.", "Formateurs : P. Pedro Javier Moya et P. Juan Andrés Jorge García-Reyes."),
            ]},
            {"title": t("Lo que leo ahora", "What I am reading now", "Ce que je lis en ce moment"), "items": [
                t("San Agustín, De civitate Dei, en latín, con el Totius Latinitatis Lexicon de Forcellini.", "St Augustine, De civitate Dei, in Latin, with Forcellini’s Totius Latinitatis Lexicon.", "Saint Augustin, De civitate Dei, en latin, avec le Totius Latinitatis Lexicon de Forcellini."),
                t("Santo Tomás de Aquino, Summa Theologiae, en latín.", "St Thomas Aquinas, Summa Theologiae, in Latin.", "Saint Thomas d’Aquin, Summa Theologiae, en latin."),
            ]},
            {"title": t("Dónde lo aplico", "Where I use it", "Où je l’applique"), "items": [
                t("Doy clases de Filosofía en el Centro Pilar Díaz de Dueñas.", "I teach Philosophy classes at Centro Pilar Díaz de Dueñas.", "Je donne des cours de philosophie au Centro Pilar Díaz de Dueñas."),
            ]},
        ],
    },
    {
        "slug": "shoreless-lake",
        "area": "hum",
        "inst": t("Shoreless Lake School", "Shoreless Lake School", "Shoreless Lake School"),
        "program": t("Bachillerato estadounidense (American High School Diploma)", "American High School Diploma", "Diplôme d’études secondaires américain (American High School Diploma)"),
        "place": t("Murcia, España", "Murcia, Spain", "Murcie, Espagne"),
        "start": "2013-09", "end": "2020-05",
        "status": t("Terminado", "Completed", "Terminé"),
        "summary": t(
            "Educación secundaria con el sistema estadounidense, en inglés, con exámenes AP y SAT en inglés, español y francés.",
            "Secondary education in the American system, in English, with AP and SAT exams in English, Spanish and French.",
            "Études secondaires dans le système américain, en anglais, avec examens AP et SAT en anglais, en espagnol et en français.",
        ),
        "sections": [
            {"title": t("Datos", "Details", "Détails"), "items": [
                t("Exámenes AP y SAT en inglés, español y francés.", "AP and SAT exams in English, Spanish and French.", "Examens AP et SAT en anglais, en espagnol et en français."),
                t("Después, en la misma escuela, fui profesor de griego antiguo (2022–2023).", "Later, at the same school, I taught Ancient Greek (2022–2023).", "Plus tard, dans la même école, j’ai enseigné le grec ancien (2022–2023)."),
            ]},
        ],
    },
]
