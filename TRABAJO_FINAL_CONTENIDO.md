# TRABAJO FINAL - PROGRAMACION 1
## Infraestructura

**Alumno/a:** Salinas, Pablo  
**Dia de cursada:** Lunes  
**Repositorio GitHub:** https://github.com/p4b3l1t0/infra-check  
**Fecha:** Julio 2026

---

> **Nota para vos:** Este documento es una base. Cambia frases, agrega detalles tuyos (como te fue en clase, que maquina usas, por que elegiste este tema) y revisa que el numero de unidad coincida con tu libro impreso.

---

## PUNTO 2 - ANALISIS TEORICO

### Unidad elegida: Unidad 9 - Manejo de archivos y excepciones

En esta unidad el libro explica como Python trabaja con archivos de texto y como anticipar errores usando `try/except`. Para mi, fue una de las partes mas utiles del cursado porque en infraestructura casi todo pasa por leer configuraciones, logs o inventarios guardados en disco.

**Resumen de la unidad**

El material muestra que abrir un archivo no es solo usar `open()`: hay que definir el modo (`"r"`, `"w"`, `"a"`), indicar la codificacion cuando hace falta (`encoding="utf-8"`) y cerrar el recurso. Con `with open(...) as archivo` el cierre es automatico, lo cual evita dejar archivos bloqueados.

Tambien se presenta la lectura linea por linea con un bucle `for`, util para logs grandes, y la escritura con `"w"` o `"a"` segun queramos reemplazar o agregar contenos.

En cuanto a excepciones, la idea central es no dejar que el programa se corte sin avisar. Errores como `FileNotFoundError` o `PermissionError` se pueden capturar y traducir en un mensaje entendible para quien usa la herramienta. El libro insiste en capturar excepciones especificas en lugar de un `except:` generico, y eso lo aplique directamente en mi proyecto cuando valido el JSON de hosts.

**Por que elegi esta unidad**

Mi programa InfraCheck depende de leer un archivo JSON con servidores y de guardar un reporte en texto. Sin entender bien archivos y excepciones, cualquier ruta mal escrita o JSON corrupto hubiera roto la ejecucion sin explicacion clara.

---

### Cheatsheet ampliada - Archivos y excepciones en Python

#### Apertura y cierre

| Operacion | Codigo | Comentario |
|-----------|--------|------------|
| Leer todo | `contenido = archivo.read()` | Cuidado con archivos muy grandes |
| Leer lineas | `lineas = archivo.readlines()` | Devuelve lista con `\n` |
| Iterar | `for linea in archivo:` | Forma eficiente para logs |
| Escritura | `open(ruta, "w", encoding="utf-8")` | Sobrescribe el archivo |
| Anexar | `open(ruta, "a", encoding="utf-8")` | Agrega al final |
| Context manager | `with open(...) as f:` | Recomendado siempre |

#### Modos utiles (no siempre en el libro basico)

| Modo | Significado |
|------|-------------|
| `"r+"` | Lectura y escritura |
| `"x"` | Crear archivo nuevo; falla si existe |
| `"rb"` / `"wb"` | Modo binario (imagenes, backups) |

#### Funciones del modulo `os` relacionadas

```python
import os

os.path.exists("ruta")      # True si existe (archivo o carpeta)
os.path.isfile("ruta")      # True si es archivo
os.path.isdir("ruta")       # True si es directorio
os.makedirs("carpeta", exist_ok=True)  # Crea carpetas anidadas
os.path.join("reportes", "salida.txt") # Une rutas sin hardcodear barras
```

#### Excepciones frecuentes

| Excepcion | Cuando aparece |
|-----------|----------------|
| `FileNotFoundError` | Ruta inexistente al leer |
| `PermissionError` | Sin permisos de lectura/escritura |
| `IsADirectoryError` | Se intento abrir una carpeta como archivo |
| `json.JSONDecodeError` | JSON mal formado (extra del proyecto) |
| `UnicodeDecodeError` | Encoding incorrecto al leer texto |

#### Patron recomendado

```python
try:
    with open("datos/hosts.json", "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
except FileNotFoundError:
    print("No se encontro el archivo de configuracion.")
except json.JSONDecodeError as error:
    print(f"El JSON tiene un error de sintaxis: {error}")
```

#### Metodos extra utiles para archivos

```python
# pathlib (alternativa moderna a os.path)
from pathlib import Path

ruta = Path("datos") / "hosts.json"
if ruta.is_file():
    texto = ruta.read_text(encoding="utf-8")

# shutil para copiar/mover archivos
import shutil
shutil.copy("origen.txt", "destino.txt")
```

---

### Reflexion sobre un principio del Zen de Python

**Principio elegido:** *"Explicit is better than implicit"*  
*(Explicito es mejor que implicito)*

Este principio dice que el codigo debe dejar claro lo que hace, sin obligar a adivinar comportamientos ocultos.

**Explicacion**

En Python hay formas "magicas" de resolver cosas rapido, pero muchas veces eso dificulta el mantenimiento. Ser explicito significa nombrar bien las variables, devolver valores claros y no esconder efectos secundarios dentro de funciones que parecen simples.

**Ejemplo 1 - Buen uso (mi proyecto)**

En `modulos/escaneo.py`, la funcion `verificar_puerto` devuelve una tupla `(estado, detalle)`. No devuelve solo `True/False` porque en infraestructura necesitas saber *por que* fallo la conexion (timeout, host invalido, puerto cerrado). Eso hace explicito el resultado y facilita el reporte.

**Ejemplo 2 - Mal vs bien**

```python
# Implicito: no se entiende que significa True
def host_ok(host):
    try:
        socket.create_connection((host, 80), timeout=2)
        return True
    except Exception:
        return False

# Explicito: el llamador recibe contexto
def verificar_puerto(host, puerto, timeout=3):
    try:
        with socket.create_connection((host, puerto), timeout=timeout):
            return ("OK", "Puerto accesible")
    except socket.timeout:
        return ("FALLA", "Tiempo de espera agotado")
```

El segundo enfoque es mas largo, pero cuando algo falla a las 3 de la manana en un parcial de produccion (o en un examen oral), agradece saber el motivo sin depurar a ciegas.

---

## PUNTO 3 - DEFENSA ESCRITA DEL PROYECTO

### Presentacion general

Desarrolle **InfraCheck**, una herramienta de consola que lee un inventario de hosts desde JSON y verifica conectividad TCP por puerto. La idea surgio de tareas basicas de infra: antes de asumir que "el servidor esta caido", conviene comprobar si el puerto responde.

Enlace al codigo: https://github.com/p4b3l1t0/infra-check

### Funciones y modulos principales

| Archivo | Responsabilidad |
|---------|-----------------|
| `main.py` | Orquesta el flujo: argumentos, validacion, escaneo, reporte |
| `modulos/validadores.py` | Modulo propio: valida JSON y datos de cada host |
| `modulos/escaneo.py` | Intenta conexion TCP con `socket` |
| `modulos/reportes.py` | Muestra tabla con `colorama` y guarda TXT con `tabulate` |

Separe responsabilidades para que cada archivo tenga un rol claro. Si manana quiero cambiar solo la salida (por ejemplo exportar CSV), toco `reportes.py` sin mezclar logica de red.

### Docstrings y comentarios

Documente funciones publicas con docstrings siguiendo PEP 257: descripcion breve, parametros y valor de retorno. Evite comentarios obvios del tipo `# incrementa i`; preferi nombres de variables descriptivos (`hosts_validos`, `errores_validacion`).

Los comentarios que deje explican decisiones puntuales, no el lenguaje Python en si.

### Buenas practicas y modularizacion

- Funciones cortas con una tarea cada una.
- Uso de listas y diccionarios: cada host es un `dict`, los resultados se acumulan en una `list`, y `verificar_puerto` retorna una `tuple`.
- Manejo de excepciones especificas: `FileNotFoundError`, `JSONDecodeError`, errores de `socket`.
- Lectura y escritura de archivos con `with open` y `encoding="utf-8"`.

### PEP 8 y Zen de Python

Respete PEP 8 en indentacion, nombres en minusculas con guion bajo y lineas razonablemente cortas. Del Zen aplique especialmente:

- *Simple is better than complex*: no agregue interfaz grafica ni base de datos; es una herramienta de consola acotada.
- *Readability counts*: priorice codigo legible para quien corrige el final.
- *Errors should never pass silently*: los errores de archivo y red se informan al usuario.

### Entorno virtual (venv)

Creo el entorno con `python -m venv venv` y activo segun el sistema operativo. Las dependencias quedan en `requirements.txt` para que cualquier companero (o el profesor) replique el mismo entorno con `pip install -r requirements.txt`.

Esto evita mezclar librerias de otros proyectos y es la forma habitual de trabajar en equipo sin el clasico "en mi maquina anda".

### Contenido del README.md

El README describe el proposito del programa, requisitos, pasos para crear el venv, instalar dependencias, ejecutar ejemplos y el formato esperado del JSON. Tambien documenta la estructura de carpetas y las practicas aplicadas, para que quien entre al repo entienda el proyecto sin leer todo el codigo primero.

### Librerias externas elegidas

1. **tabulate**: arma tablas legibles en consola y en el reporte de texto.
2. **colorama**: resalta estados OK/FALLA en terminal; en Windows ayuda mucho porque el color nativo suele ser limitado.

Podria haber hecho tablas "a mano" con strings, pero usar una libreria estable ahorra tiempo y reduce errores de formato.

---

## PUNTO 5 - MI EXPERIENCIA CON LA MATERIA

*(Este apartado no impacta la nota numerica, pero conviene escribirlo en tu voz.)*

Arranque la materia sin saber casi nada de programacion. Al principio me costo pensar en pasos logicos: yo queria el resultado final y me frustraba cuando un error de indentacion me tiraba todo el programa. Con el tiempo fui entendiendo que programar es ir probando, leyendo el error y corrigiendo de a poco.

Lo que mas me sirvio fue practicar funciones y diccionarios, porque antes mezclaba todo en un solo bloque gigante. Cuando empezamos con archivos y excepciones senti que el curso se conecto con lo que hacemos en infra: logs, configs, reportes.

Todavia me cuesta retener todas las funciones built-in de memoria, pero hoy me siento mas seguro/a leyendo codigo ajeno y explicando que hace cada parte. Me llevo la costumbre de documentar y de usar un venv aunque sea un trabajo chico.

Del cursado me gustaria conservar las practicas guiadas; a veces el ritmo teorico-practico se sentia apretado y hubiera ayudado mas ejemplos ligados a redes o servidores, que es lo que vemos en nuestra carrera.

**Consejo para quien empieza:** no copies codigo sin entenderlo. Cambia una linea, rompe a proposito, mira el error y volve a arreglarlo. Eso es lo que mas confianza me dio.

---

## CHECKLIST DE ENTREGA

- [ ] Subir proyecto a GitHub
- [ ] Invitar a **juampaweb** como colaborador (si el repo es privado)
- [ ] Probar `python main.py` con venv activo
- [ ] Exportar este documento a PDF: `Apellido_Nombre_Final_DiaCursada.pdf`
- [ ] Mail a juan.pablo.sosa@istea.com.ar con asunto: `Final Programacion 1 | Apellido, Nombre | Dia Cursada`
- [ ] Incluir link al repo en el PDF y en el cuerpo del mail
