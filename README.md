# InfraCheck

Trabajo final de **Programación 1** — Carrera Infraestructura (ISTEA).

Lo hice pensando en tareas básicas de infra: a veces hay que revisar si un servicio responde antes de asumir que "está caído todo". Este programa lee una lista de hosts desde un archivo JSON, prueba si el puerto TCP responde y muestra el resultado en pantalla. También guarda un reporte en texto por si lo necesitás después.

**Repo:** https://github.com/p4b3l1t0/infra-check

---

## Qué hace

1. Lee el archivo `datos/hosts.json` (o uno que le pases por parámetro).
2. Valida que cada registro tenga nombre, host y puerto bien cargados.
3. Intenta conectarse por TCP a cada host/puerto.
4. Muestra una tabla en consola (con colores si el host responde o no).
5. Guarda un `.txt` en la carpeta `reportes/`.

---

## Qué necesitás para correrlo

- Python 3.10 o superior
- Internet (para probar hosts reales del ejemplo)
- Windows, Linux o macOS

---

## Cómo instalarlo y ejecutarlo

### 1. Clonar el repo

```bash
git clone https://github.com/p4b3l1t0/infra-check.git
cd infra-check
```

### 2. Crear el entorno virtual (venv)

En la materia vimos que conviene usar `venv` para no mezclar librerías de un proyecto con otro. Cada persona puede recrear el mismo entorno con el `requirements.txt`.

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

Cuando el entorno está activo, vas a ver `(venv)` al principio de la línea de la terminal.

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

Usé dos librerías externas:

- **tabulate** — para armar las tablas del reporte y de la consola.
- **colorama** — para marcar en verde/rojo si el puerto responde o no (en Windows ayuda bastante).

El resto del código usa módulos de la biblioteca estándar (`socket`, `json`, `argparse`, etc.).

### 4. Ejecutar

Con la configuración de ejemplo:

```bash
python main.py
```

Otros ejemplos:

```bash
# Usar otro archivo de hosts
python main.py --archivo datos/mis_servidores.json

# Solo ver en pantalla, sin guardar reporte
python main.py --sin-archivo

# Esperar más segundos por host
python main.py --timeout 5
```

---

## Formato del JSON de hosts

Tiene que ser una lista de objetos así:

```json
[
  {
    "nombre": "Servidor web",
    "host": "192.168.1.10",
    "puerto": 443
  }
]
```

En `datos/hosts.json` dejé algunos ejemplos (DNS de Google, Cloudflare, etc.) para probar.

---

## Estructura del proyecto

```
infra-check/
├── main.py                 # Arranca el programa
├── modulos/
│   ├── validadores.py      # Módulo propio: valida el JSON
│   ├── escaneo.py          # Prueba conexión TCP
│   └── reportes.py         # Tabla en consola y archivo de salida
├── datos/
│   └── hosts.json
├── reportes/               # Se crean acá los .txt al ejecutar
├── requirements.txt
└── README.md
```

Separé la lógica en módulos para que sea más fácil de leer y mantener. `validadores.py` lo hice yo; el resto también está modularizado con funciones chicas y docstrings.

---

## Ejemplo de salida

```
Escaneando 4 host(s)...

Resultado del escaneo:

+------------------+----------+--------+--------+----------------------------+
| Servicio         | Host     | Puerto | Estado | Detalle                    |
+==================+==========+========+========+============================+
| Google DNS       | 8.8.8.8  |     53 | OK     | Puerto accesible           |
| ...              | ...      |    ... | ...    | ...                        |
+------------------+----------+--------+--------+----------------------------+

Resumen: 3/4 servicios respondiendo.

Reporte guardado en: reportes/reporte_infra_20260703_220112.txt
```

---

## Notas del desarrollo

- Docstrings en las funciones principales (PEP 257).
- Código ordenado según PEP 8.
- Manejo de errores con `try/except` (archivo inexistente, JSON mal formado, errores de red).
- Uso de listas, diccionarios y tuplas (por ejemplo, `verificar_puerto` devuelve `(estado, detalle)`).
- Del Zen de Python traté de aplicar *"Explicit is better than implicit"*: en vez de devolver solo True/False, el programa indica por qué falló la conexión.

---

**Autor:** Pablo Salinas — Programación 1 — Infraestructura — ISTEA
