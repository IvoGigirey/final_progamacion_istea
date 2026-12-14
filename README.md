# Sistema de Gestión de Tickets de Soporte Técnico

## Descripción del proyecto

Este proyecto consiste en el desarrollo de un sistema de gestión de tickets de soporte técnico realizado en Python como trabajo final de la Tecnicatura Superior en Soporte de Infraestructura del ISTEA.

La aplicación permite registrar, consultar, modificar y eliminar tickets de soporte técnico. Cuenta con dos interfaces de uso:

- **Interfaz de consola (CLI):** permite administrar los tickets desde una terminal.
- **Interfaz web:** desarrollada con Flask y Bootstrap, permite gestionar los tickets desde un navegador.

Los datos se almacenan en un archivo JSON, compartido por ambas interfaces.

## Funcionalidades

### Gestión de tickets

- Crear nuevos tickets.
- Listar todos los tickets registrados.
- Buscar tickets por su identificador.
- Consultar el detalle de cada ticket.
- Modificar título, descripción y prioridad.
- Cambiar el estado de un ticket.
- Eliminar tickets.

### Estados disponibles

Los tickets pueden tener únicamente los siguientes estados:

- `abierto`
- `en_curso`
- `resuelto`

### Prioridades disponibles

- `alta`
- `media`
- `baja`

### Otras funcionalidades

- Generación automática de identificadores.
- Registro de eventos mediante archivos de log.
- Validación de los datos ingresados.
- Panel web con estadísticas de tickets.
- Manejo de errores y páginas personalizadas.
- Persistencia de datos mediante JSON.

## Tecnologías utilizadas

| Tecnología | Utilización |
|---|---|
| Python | Lenguaje principal |
| Flask | Desarrollo de la aplicación web |
| Rich | Interfaz visual de consola |
| Tabulate | Presentación de información en tablas |
| JSON | Almacenamiento de tickets |
| HTML5 | Estructura de las páginas |
| CSS3 | Estilos visuales |
| Bootstrap 5 | Diseño adaptable de la interfaz web |
| Chart.js | Visualización de estadísticas |
| Git | Control de versiones |

## Estructura del proyecto

```text
sistema-tickets/
│
├── app.py
├── main.py
│
├── src/
│   ├── __init__.py
│   ├── tickets.py
│   ├── almacenamiento.py
│   └── reportes.py
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── tickets.html
│   ├── crear_ticket.html
│   ├── detalle_ticket.html
│   ├── modificar_ticket.html
│   ├── estadisticas.html
│   └── error.html
│
├── static/
│   ├── css/
│   │   └── estilos.css
│   └── js/
│       └── scripts.js
│
├── data/
│   └── tickets.json
│
├── logs/
│   └── helpdesk.log
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/IvoGigirey/final_progamacion_istea.git
```

Ingresar al directorio del proyecto:

```bash
cd sistema-tickets
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

En Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

## Ejecución del sistema

El proyecto dispone de dos formas de ejecución.

### Interfaz de consola

Ejecutar:

```bash
python main.py
```

Desde el menú principal se pueden realizar las operaciones de gestión de tickets.

### Interfaz web

Ejecutar:

```bash
python app.py
```

Abrir el navegador e ingresar a:

```text
http://127.0.0.1:5000
```

La aplicación web permite administrar los tickets mediante una interfaz gráfica.

**Nota:** Bootstrap y Chart.js se cargan mediante CDN, por lo que se necesita conexión a Internet para visualizar correctamente esos recursos.

## Almacenamiento de datos

Los tickets se guardan en:

```text
data/tickets.json
```

El sistema utiliza el módulo `json` de Python para leer y guardar la información.

Ambas interfaces trabajan sobre el mismo archivo, por lo que los cambios realizados desde la consola también se reflejan en la aplicación web y viceversa.

## Registro de eventos

El sistema utiliza el módulo `logging` de Python para registrar las operaciones realizadas.

Los registros se almacenan en:

```text
logs/helpdesk.log
```

Se registran eventos como la creación, modificación, cambio de estado y eliminación de tickets.

## Control de versiones

El proyecto utiliza Git para registrar los cambios realizados durante el desarrollo.

Los avances se guardan mediante commits descriptivos, permitiendo mantener un historial de las modificaciones.

## Uso de inteligencia artificial

Durante el desarrollo se utilizó inteligencia artificial como herramienta de apoyo para:

- Comprender conceptos de Python y Flask.
- Analizar errores y buscar posibles soluciones.
- Revisar y mejorar partes del código.
- Organizar la estructura del proyecto.
- Mejorar la documentación.

Las sugerencias obtenidas fueron revisadas, adaptadas e implementadas durante el desarrollo y las pruebas del sistema.

## Autor

Proyecto desarrollado por Ivo Gigirey como trabajo final de Programación – ISTEA.

