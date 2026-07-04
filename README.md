# InfraCheck

**Repositorio:** https://github.com/p4b3l1t0/infra-check

Herramienta de consola pensada para estudiantes y tareas de infraestructura. Lee un inventario de servicios desde un archivo JSON, comprueba si los puertos TCP responden y deja un reporte legible en pantalla y en un archivo de texto.

## Que hace el programa

1. Carga hosts desde `datos/hosts.json` (o desde otro archivo que indiques).
2. Valida que cada registro tenga nombre, host y puerto correcto.
3. Intenta conectarse por TCP a cada host/puerto.
4. Muestra una tabla en consola con colores.
5. Guarda un reporte en la carpeta `reportes/`.

## Requisitos del sistema

- Python 3.10 o superior
- Conexion a red (para probar hosts reales)
- Windows, Linux o macOS

## Instalacion y ejecucion

### 1. Clonar o descargar el repositorio

```bash
git clone https://github.com/p4b3l1t0/infra-check.git
cd infra-check
```

### 2. Crear y activar el entorno virtual

En Windows (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

En Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

Usamos `venv` para aislar las dependencias del proyecto y evitar conflictos con otros programas Python instalados en la maquina. En un equipo de trabajo, cada desarrollador puede recrear el mismo entorno con `requirements.txt`.

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

Librerias externas usadas:

- **tabulate**: formatea tablas en consola y en archivos de reporte.
- **colorama**: muestra estados OK/FALLA con colores en terminal.

### 4. Ejecutar el programa

Escaneo con configuracion por defecto:

```bash
python main.py
```

Usar otro archivo de hosts:

```bash
python main.py --archivo datos/mis_servidores.json
```

Solo ver resultados en pantalla, sin guardar archivo:

```bash
python main.py --sin-archivo
```

Cambiar timeout de conexion:

```bash
python main.py --timeout 5
```

## Formato del archivo de hosts

El JSON debe ser una lista de objetos con esta estructura:

```json
[
  {
    "nombre": "Servidor web",
    "host": "192.168.1.10",
    "puerto": 443
  }
]
```

## Estructura del proyecto

```
infra-check/
├── main.py                 # Punto de entrada
├── modulos/
│   ├── validadores.py      # Validacion de datos (modulo propio)
│   ├── escaneo.py          # Logica de conectividad
│   └── reportes.py         # Salida con tabulate y colorama
├── datos/
│   └── hosts.json          # Inventario de ejemplo
├── reportes/               # Reportes generados (se crea al ejecutar)
├── requirements.txt
└── README.md
```

## Ejemplos de salida

Al ejecutar el programa veras una tabla similar a:

```
Servicio          Host        Puerto  Estado  Detalle
Google DNS        8.8.8.8     53      OK      Puerto accesible
...
```

Ademas se crea un archivo en `reportes/reporte_infra_YYYYMMDD_HHMMSS.txt`.

## Buenas practicas aplicadas

- **PEP 8**: nombres claros, funciones cortas, imports ordenados.
- **PEP 257**: docstrings en modulos y funciones publicas.
- **Zen de Python**: codigo simple y legible (`Explicit is better than implicit`), manejo explicito de errores con excepciones, y una sola responsabilidad por modulo.
- **Modularizacion**: la validacion, el escaneo y los reportes estan separados.
- **Manejo de errores**: se capturan problemas de archivo, JSON invalido y errores de red.

## Autor

Pablo Salinas - Programacion 1 - Infraestructura - ISTEA

## Entrega academica

Si el repositorio es privado, agregar como colaborador de lectura al usuario **juampaweb** para la correccion del trabajo final.
