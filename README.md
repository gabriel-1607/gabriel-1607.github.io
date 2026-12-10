# gabriel-1607.github.io

Sitio personal de **Gabriel Ambrosini Cabrera**: docencia (latín, griego antiguo, filosofía, tutoría académica) y tecnología (Django, bases de datos, redes e infraestructura de TI). En español (`/`), inglés (`/en/`) y francés (`/fr/`).

*Personal website of Gabriel Ambrosini Cabrera, in Spanish, English and French. All the data is also in [`datos/perfil.json`](datos/perfil.json).*

## Tres tipos de página

| Tipo | Para qué | Ejemplos |
| --- | --- | --- |
| **Resumen** | Lo esencial en pocos minutos | `/`, `/docencia/`, `/tecnologia/`, `/cv/`, `/servicios/`, `/contacto/` |
| **Panorama completo** | Todo un tema en una página, con desplegables, pestañas y filtros | `/trayectoria/`, `/formacion/`, `/proyectos/`, `/habilidades/`, `/idiomas/`, `/cronologia/`, `/ficha/` |
| **Ficha de detalle** | Un solo elemento con todo su detalle | `/trayectoria/eq-soluciones/`, `/proyectos/sep/`, `/formacion/filosofia/`, `/idiomas/latin/` … |

Además: buscador (`/buscar/`), mapa del sitio (`/mapa-del-sitio/`), `sitemap.xml`, `llms.txt` y los datos completos en `datos/perfil.json`.

## Cómo está hecho

- HTML estático generado, CSS y JavaScript propios, sin frameworks ni dependencias externas. Las fuentes (Source Serif 4, IBM Plex Sans e IBM Plex Mono) están alojadas en `assets/fonts/`.
- Sin cookies ni rastreadores. El tema claro u oscuro se recuerda en el navegador.
- Todo el contenido sale de los archivos de `fuente/contenido/`:

| Archivo | Qué contiene |
| --- | --- |
| `base.py` | Datos personales, rutas de las páginas y textos de la interfaz |
| `trayectoria.py` | Puestos de trabajo |
| `formacion.py` | Estudios, certificados, formación filosófica y lecturas |
| `proyectos.py` | Proyectos |
| `habilidades.py` | Habilidades e idiomas |
| `otros.py` | Portada, perfiles de docencia y tecnología, servicios, preguntas frecuentes, cronología y cifras |

## Cómo actualizar el sitio

1. Edita el archivo de `fuente/contenido/` que corresponda. Cada texto va en los tres idiomas con `t("español", "English", "français")`.
2. Desde la raíz del repositorio, ejecuta:

   ```bash
   python3 fuente/construir.py
   ```

   Solo necesita Python 3.9 o superior, sin paquetes adicionales. Regenera todas las páginas, el buscador, `datos/perfil.json`, `sitemap.xml` y `llms.txt`, y borra las páginas que ya no existan en los datos (la lista está en `datos/manifiesto.json`).
3. Sube los cambios a GitHub. GitHub Pages publica el sitio tal cual (hay un archivo `.nojekyll`).

Para ver el sitio en tu computadora: `python3 -m http.server` en la raíz y abre <http://localhost:8000>.

La lista de datos, imágenes y enlaces que faltan está en [`fuente/PENDIENTES.md`](fuente/PENDIENTES.md).

## Nota

`/latin/` no forma parte de este repositorio: es el sitio del curso de latín, publicado desde el repositorio [`latin`](https://github.com/gabriel-1607/latin).
