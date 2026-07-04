"""Genera el PDF del trabajo final de Programacion 1."""

from pathlib import Path

from fpdf import FPDF

# Datos del alumno
APELLIDO = "Salinas"
NOMBRE = "Pablo"
DIA_CURSADA = "Lunes"
GITHUB_URL = "https://github.com/p4b3l1t0/infra-check"
OUTPUT = Path(__file__).parent / f"{APELLIDO}_{NOMBRE}_Final_{DIA_CURSADA}.pdf"

FONT_DIR = Path(r"C:\Windows\Fonts")


class TrabajoFinalPDF(FPDF):
    """Documento PDF con encabezado y pie de pagina."""

    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Arial", "I", 9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, f"Salinas Pablo - Programacion 1 - Infraestructura", align="L")
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 9)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Pagina {self.page_no()}", align="C")


def configurar_fuentes(pdf):
    """Registra fuentes del sistema para soportar tildes."""
    pdf.add_font("Arial", "", str(FONT_DIR / "arial.ttf"))
    pdf.add_font("Arial", "B", str(FONT_DIR / "arialbd.ttf"))
    pdf.add_font("Arial", "I", str(FONT_DIR / "ariali.ttf"))
    pdf.add_font("Code", "", str(FONT_DIR / "cour.ttf"))


def titulo_seccion(pdf, texto, nivel=1):
    """Agrega un titulo de seccion con estilo."""
    pdf.ln(4)
    if nivel == 1:
        pdf.set_font("Arial", "B", 14)
        pdf.set_text_color(25, 55, 95)
    elif nivel == 2:
        pdf.set_font("Arial", "B", 12)
        pdf.set_text_color(35, 70, 110)
    else:
        pdf.set_font("Arial", "B", 11)
        pdf.set_text_color(50, 50, 50)
    pdf.multi_cell(0, 7, texto)
    pdf.set_text_color(0, 0, 0)
    pdf.ln(2)


def parrafo(pdf, texto):
    """Parrafo justificado."""
    pdf.set_font("Arial", "", 11)
    pdf.multi_cell(0, 6, texto)
    pdf.ln(2)


def lista_item(pdf, texto):
    """Item de lista con vineta."""
    pdf.set_font("Arial", "", 11)
    x = pdf.get_x()
    pdf.cell(6, 6, "-")
    pdf.multi_cell(0, 6, texto)
    pdf.set_x(x)
    pdf.ln(1)


def codigo(pdf, texto):
    """Bloque de codigo con fondo gris claro."""
    pdf.set_fill_color(245, 245, 245)
    pdf.set_font("Code", "", 9)
    pdf.multi_cell(0, 5, texto, fill=True)
    pdf.ln(3)


def tabla_simple(pdf, encabezados, filas, anchos):
    """Tabla basica con encabezado azul."""
    pdf.set_font("Arial", "B", 10)
    pdf.set_fill_color(230, 240, 250)
    for i, col in enumerate(encabezados):
        pdf.cell(anchos[i], 8, col, border=1, fill=True)
    pdf.ln()

    pdf.set_font("Arial", "", 9)
    fill = False
    for fila in filas:
        altura = 7
        for i, valor in enumerate(fila):
            pdf.cell(anchos[i], altura, valor, border=1, fill=fill)
        pdf.ln()
        fill = not fill
    pdf.ln(4)


def portada(pdf):
    """Primera pagina con datos del trabajo."""
    pdf.add_page()
    ancho = pdf.w - pdf.l_margin - pdf.r_margin
    pdf.ln(35)
    pdf.set_font("Arial", "B", 22)
    pdf.set_text_color(25, 55, 95)
    pdf.cell(ancho, 12, "Trabajo Final", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Arial", "B", 16)
    pdf.cell(ancho, 10, "Programacion 1", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(8)
    pdf.set_font("Arial", "", 14)
    pdf.set_text_color(60, 60, 60)
    pdf.cell(ancho, 8, "Carrera: Infraestructura", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(ancho, 8, "Profesor: Juan Pablo Sosa", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(20)

    pdf.set_font("Arial", "", 12)
    pdf.set_text_color(0, 0, 0)
    datos = [
        ("Alumno:", f"{APELLIDO}, {NOMBRE}"),
        ("Dia de cursada:", DIA_CURSADA),
        ("Fecha de entrega:", "Julio 2026"),
        ("Proyecto:", "InfraCheck - Verificador de conectividad"),
        ("Repositorio GitHub:", GITHUB_URL),
    ]
    for etiqueta, valor in datos:
        pdf.set_font("Arial", "B", 11)
        pdf.cell(48, 8, etiqueta)
        pdf.set_font("Arial", "", 11)
        pdf.multi_cell(0, 8, valor)
        pdf.ln(1)

    pdf.ln(15)
    pdf.set_font("Arial", "I", 10)
    pdf.set_text_color(80, 80, 80)
    pdf.multi_cell(
        0,
        6,
        "Documento que incluye el analisis teorico (Punto 2), "
        "la defensa escrita del proyecto (Punto 3) y la reflexion "
        "personal sobre la materia (Punto 5).",
        align="C",
    )


def punto_2(pdf):
    """Analisis teorico y cheatsheet."""
    pdf.add_page()
    titulo_seccion(pdf, "PUNTO 2 - ANALISIS TEORICO", 1)

    titulo_seccion(pdf, "Unidad elegida: Unidad 9 - Manejo de archivos y excepciones", 2)
    parrafo(
        pdf,
        "En esta unidad el libro explica como Python trabaja con archivos de texto "
        "y como anticipar errores usando try/except. Para mi fue una de las partes "
        "mas utiles del cursado, porque en infraestructura casi todo pasa por leer "
        "configuraciones, logs o inventarios guardados en disco.",
    )

    titulo_seccion(pdf, "Resumen de la unidad", 3)
    parrafo(
        pdf,
        "El material muestra que abrir un archivo no es solo usar open(): hay que "
        "definir el modo (\"r\", \"w\", \"a\"), indicar la codificacion cuando hace "
        "falta (encoding=\"utf-8\") y cerrar el recurso. Con with open(...) as archivo "
        "el cierre es automatico, lo cual evita dejar archivos bloqueados.",
    )
    parrafo(
        pdf,
        "Tambien se presenta la lectura linea por linea con un bucle for, util para "
        "logs grandes, y la escritura con \"w\" o \"a\" segun queramos reemplazar o "
        "agregar contenidos.",
    )
    parrafo(
        pdf,
        "En cuanto a excepciones, la idea central es no dejar que el programa se corte "
        "sin avisar. Errores como FileNotFoundError o PermissionError se pueden capturar "
        "y traducir en un mensaje entendible. El libro insiste en capturar excepciones "
        "especificas en lugar de un except generico, y eso lo aplique en mi proyecto "
        "al validar el JSON de hosts.",
    )

    titulo_seccion(pdf, "Por que elegi esta unidad", 3)
    parrafo(
        pdf,
        "Mi programa InfraCheck depende de leer un archivo JSON con servidores y de "
        "guardar un reporte en texto. Sin entender bien archivos y excepciones, "
        "cualquier ruta mal escrita o JSON corrupto hubiera roto la ejecucion sin "
        "explicacion clara.",
    )

    titulo_seccion(pdf, "Cheatsheet ampliada - Archivos y excepciones", 2)
    parrafo(pdf, "Apertura y cierre de archivos:")
    tabla_simple(
        pdf,
        ["Operacion", "Codigo", "Comentario"],
        [
            ["Leer todo", "archivo.read()", "Cuidado con archivos grandes"],
            ["Leer lineas", "archivo.readlines()", "Devuelve lista con salto de linea"],
            ["Iterar", "for linea in archivo:", "Eficiente para logs"],
            ["Escritura", 'open(ruta, "w")', "Sobrescribe el archivo"],
            ["Anexar", 'open(ruta, "a")', "Agrega al final"],
            ["Context manager", "with open(...) as f:", "Recomendado siempre"],
        ],
        [35, 55, 90],
    )

    parrafo(pdf, "Modos utiles (no siempre en el libro basico):")
    tabla_simple(
        pdf,
        ["Modo", "Significado"],
        [
            ['"r+"', "Lectura y escritura"],
            ['"x"', "Crea archivo nuevo; falla si existe"],
            ['"rb" / "wb"', "Modo binario (imagenes, backups)"],
        ],
        [40, 140],
    )

    titulo_seccion(pdf, "Funciones del modulo os", 3)
    codigo(
        pdf,
        "import os\n\n"
        "os.path.exists('ruta')       # True si existe\n"
        "os.path.isfile('ruta')       # True si es archivo\n"
        "os.path.isdir('ruta')        # True si es directorio\n"
        "os.makedirs('carpeta', exist_ok=True)\n"
        "os.path.join('reportes', 'salida.txt')",
    )

    parrafo(pdf, "Excepciones frecuentes:")
    tabla_simple(
        pdf,
        ["Excepcion", "Cuando aparece"],
        [
            ["FileNotFoundError", "Ruta inexistente al leer"],
            ["PermissionError", "Sin permisos de lectura/escritura"],
            ["IsADirectoryError", "Se intento abrir una carpeta como archivo"],
            ["json.JSONDecodeError", "JSON mal formado"],
            ["UnicodeDecodeError", "Encoding incorrecto al leer texto"],
        ],
        [55, 125],
    )

    titulo_seccion(pdf, "Patron recomendado", 3)
    codigo(
        pdf,
        "try:\n"
        "    with open('datos/hosts.json', 'r', encoding='utf-8') as archivo:\n"
        "        datos = json.load(archivo)\n"
        "except FileNotFoundError:\n"
        "    print('No se encontro el archivo de configuracion.')\n"
        "except json.JSONDecodeError as error:\n"
        "    print(f'El JSON tiene un error: {error}')",
    )

    titulo_seccion(pdf, "Metodos extra utiles (pathlib y shutil)", 3)
    codigo(
        pdf,
        "from pathlib import Path\n\n"
        "ruta = Path('datos') / 'hosts.json'\n"
        "if ruta.is_file():\n"
        "    texto = ruta.read_text(encoding='utf-8')\n\n"
        "import shutil\n"
        "shutil.copy('origen.txt', 'destino.txt')",
    )

    pdf.add_page()
    titulo_seccion(pdf, "Reflexion sobre un principio del Zen de Python", 2)
    parrafo(pdf, 'Principio elegido: "Explicit is better than implicit"')
    parrafo(pdf, "(Explicito es mejor que implicito)")
    parrafo(
        pdf,
        "Este principio dice que el codigo debe dejar claro lo que hace, sin obligar "
        "a adivinar comportamientos ocultos. En Python hay formas rapidas de resolver "
        "cosas, pero muchas veces eso dificulta el mantenimiento. Ser explicito "
        "significa nombrar bien las variables, devolver valores claros y no esconder "
        "efectos secundarios.",
    )

    titulo_seccion(pdf, "Ejemplo 1 - Buen uso en mi proyecto", 3)
    parrafo(
        pdf,
        "En modulos/escaneo.py, la funcion verificar_puerto devuelve una tupla "
        "(estado, detalle). No devuelve solo True/False porque en infraestructura "
        "necesitas saber por que fallo la conexion (timeout, host invalido, puerto "
        "cerrado). Eso hace explicito el resultado y facilita el reporte.",
    )

    titulo_seccion(pdf, "Ejemplo 2 - Enfoque implicito vs explicito", 3)
    codigo(
        pdf,
        "# Implicito: no se entiende que significa True\n"
        "def host_ok(host):\n"
        "    try:\n"
        "        socket.create_connection((host, 80), timeout=2)\n"
        "        return True\n"
        "    except Exception:\n"
        "        return False\n\n"
        "# Explicito: el llamador recibe contexto\n"
        "def verificar_puerto(host, puerto, timeout=3):\n"
        "    try:\n"
        "        with socket.create_connection((host, puerto), timeout=timeout):\n"
        "            return ('OK', 'Puerto accesible')\n"
        "    except socket.timeout:\n"
        "        return ('FALLA', 'Tiempo de espera agotado')",
    )
    parrafo(
        pdf,
        "El segundo enfoque es mas largo, pero cuando algo falla conviene saber el "
        "motivo sin depurar a ciegas. Eso es especialmente util en tareas de "
        "infraestructura donde el diagnostico importa tanto como el resultado.",
    )


def punto_3(pdf):
    """Defensa escrita del proyecto."""
    pdf.add_page()
    titulo_seccion(pdf, "PUNTO 3 - DEFENSA ESCRITA DEL PROYECTO", 1)

    titulo_seccion(pdf, "Presentacion general", 2)
    parrafo(
        pdf,
        "Desarrolle InfraCheck, una herramienta de consola que lee un inventario de "
        "hosts desde JSON y verifica conectividad TCP por puerto. La idea surgio de "
        "tareas basicas de infra: antes de asumir que un servidor esta caido, conviene "
        "comprobar si el puerto responde.",
    )
    parrafo(pdf, f"Enlace al codigo: {GITHUB_URL}")

    titulo_seccion(pdf, "Funciones y modulos principales", 2)
    tabla_simple(
        pdf,
        ["Archivo", "Responsabilidad"],
        [
            ["main.py", "Orquesta argumentos, validacion, escaneo y reporte"],
            ["modulos/validadores.py", "Modulo propio: valida JSON y datos de hosts"],
            ["modulos/escaneo.py", "Verifica conexion TCP con socket"],
            ["modulos/reportes.py", "Salida con colorama y tabulate"],
        ],
        [55, 125],
    )
    parrafo(
        pdf,
        "Separe responsabilidades para que cada archivo tenga un rol claro. Si quiero "
        "cambiar solo la salida (por ejemplo exportar CSV), modifico reportes.py sin "
        "mezclar logica de red.",
    )

    titulo_seccion(pdf, "Docstrings y comentarios", 2)
    parrafo(
        pdf,
        "Documente funciones publicas con docstrings siguiendo PEP 257: descripcion "
        "breve, parametros y valor de retorno. Evite comentarios obvios; preferi "
        "nombres descriptivos como hosts_validos y errores_validacion.",
    )

    titulo_seccion(pdf, "Buenas practicas y modularizacion", 2)
    lista_item(pdf, "Funciones cortas con una tarea cada una.")
    lista_item(
        pdf,
        "Uso de listas, diccionarios y tuplas: cada host es un dict, los resultados "
        "se acumulan en una list, y verificar_puerto retorna una tuple.",
    )
    lista_item(
        pdf,
        "Manejo de excepciones especificas: FileNotFoundError, JSONDecodeError y "
        "errores de socket.",
    )
    lista_item(
        pdf,
        "Lectura y escritura de archivos con with open y encoding=utf-8.",
    )

    titulo_seccion(pdf, "PEP 8 y Zen de Python", 2)
    parrafo(
        pdf,
        "Respete PEP 8 en indentacion, nombres en minusculas con guion bajo y lineas "
        "razonablemente cortas. Del Zen aplique especialmente:",
    )
    lista_item(
        pdf,
        "Simple is better than complex: no agregue interfaz grafica ni base de datos.",
    )
    lista_item(pdf, "Readability counts: priorice codigo legible para quien corrige.")
    lista_item(
        pdf,
        "Errors should never pass silently: los errores se informan al usuario.",
    )

    titulo_seccion(pdf, "Entorno virtual (venv)", 2)
    parrafo(
        pdf,
        "Creo el entorno con python -m venv venv y lo activo segun el sistema "
        "operativo. Las dependencias quedan en requirements.txt para que cualquier "
        "persona replique el mismo entorno con pip install -r requirements.txt. "
        "Esto evita mezclar librerias de otros proyectos y es la forma habitual de "
        "trabajar en equipo.",
    )

    titulo_seccion(pdf, "Contenido del README.md", 2)
    parrafo(
        pdf,
        "El README describe el proposito del programa, requisitos del sistema, pasos "
        "para crear el venv, instalar dependencias, ejecutar ejemplos y el formato "
        "esperado del JSON. Tambien documenta la estructura de carpetas y las practicas "
        "aplicadas.",
    )

    titulo_seccion(pdf, "Librerias externas elegidas", 2)
    lista_item(
        pdf,
        "tabulate: arma tablas legibles en consola y en el reporte de texto.",
    )
    lista_item(
        pdf,
        "colorama: resalta estados OK/FALLA en terminal; en Windows ayuda porque "
        "el color nativo suele ser limitado.",
    )


def punto_5(pdf):
    """Reflexion personal."""
    pdf.add_page()
    titulo_seccion(pdf, "PUNTO 5 - MI EXPERIENCIA CON LA MATERIA", 1)
    parrafo(
        pdf,
        "Arranque la materia sin saber casi nada de programacion. Al principio me "
        "costo pensar en pasos logicos: yo queria el resultado final y me frustraba "
        "cuando un error de indentacion me tiraba todo el programa. Con el tiempo "
        "fui entendiendo que programar es ir probando, leyendo el error y corrigiendo "
        "de a poco.",
    )
    parrafo(
        pdf,
        "Lo que mas me sirvio fue practicar funciones y diccionarios, porque antes "
        "mezclaba todo en un solo bloque gigante. Cuando empezamos con archivos y "
        "excepciones senti que el curso se conecto con lo que hacemos en infra: "
        "logs, configs y reportes.",
    )
    parrafo(
        pdf,
        "Todavia me cuesta retener todas las funciones built-in de memoria, pero hoy "
        "me siento mas seguro leyendo codigo ajeno y explicando que hace cada parte. "
        "Me llevo la costumbre de documentar y de usar un venv aunque sea un trabajo "
        "chico.",
    )
    parrafo(
        pdf,
        "Del cursado me gustaron las practicas guiadas. A veces el ritmo teorico-practico "
        "se sentia apretado y hubiera ayudado mas ejemplos ligados a redes o servidores, "
        "que es lo que vemos en nuestra carrera.",
    )
    parrafo(
        pdf,
        "Consejo para quien empieza: no copies codigo sin entenderlo. Cambia una linea, "
        "rompe a proposito, mira el error y volve a arreglarlo. Eso es lo que mas "
        "confianza me dio.",
    )


def generar_pdf():
    """Crea el archivo PDF final."""
    pdf = TrabajoFinalPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.set_margins(20, 20, 20)
    configurar_fuentes(pdf)

    portada(pdf)
    punto_2(pdf)
    punto_3(pdf)
    punto_5(pdf)

    pdf.output(str(OUTPUT))
    return OUTPUT


if __name__ == "__main__":
    ruta = generar_pdf()
    print(f"PDF generado: {ruta}")
