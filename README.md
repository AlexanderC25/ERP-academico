# 🥐 PanApp | Gestión inteligente para Bakehouse & Co.

<p align="center">
  <strong>Un sistema de gestión para conectar ventas, inventario y producción en una panadería.</strong>
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white">
  <img alt="Django" src="https://img.shields.io/badge/Django-5.2%2B-092E20?logo=django&logoColor=white">
  <img alt="MongoDB" src="https://img.shields.io/badge/MongoDB-Atlas-47A248?logo=mongodb&logoColor=white">
  <img alt="Estado" src="https://img.shields.io/badge/Estado-En%20desarrollo-orange">
</p>

**PanApp** es una aplicación web tipo ERP desarrollada para **Bakehouse & Co.** Su objetivo es centralizar información y apoyar la administración diaria de una panadería: desde el registro de ventas y el control de ingredientes hasta el análisis de mermas y la planificación de producción.

El proyecto utiliza **Django** para la aplicación web y **MongoDB Atlas** como base de datos, conectada mediante **PyMongo**.
El proyecto meja las indicaciones dadas por el docente.

---

## 📑 Tabla de contenidos

- [Objetivo](#-objetivo)
- [Módulos del sistema](#-módulos-del-sistema)
- [Tecnologías](#-tecnologías)
- [Requisitos previos](#-requisitos-previos)
- [Instalación](#-instalación)
- [Configuración de MongoDB Atlas](#-configuración-de-mongodb-atlas)
- [Ejecución](#-ejecución)
- [Flujo principal](#-flujo-principal)
- [Datos de prueba](#-datos-de-prueba)
- [Estructura del proyecto](#-estructura-del-proyecto)
- [Seguridad](#-seguridad)
- [Estado del proyecto](#-estado-del-proyecto)
- [Documentación](#-documentación)
- [Equipo](#-equipo)

## 🎯 Objetivo

Mejorar el control operativo de Bakehouse & Co. mediante una herramienta que permita:

- Administrar productos, recetas e insumos desde un mismo sistema.
- Mantener actualizado el inventario de ingredientes.
- Registrar ventas y calcular el consumo de ingredientes según las recetas.
- Registrar mermas y estimar su impacto económico.
- Consultar indicadores para evaluar el funcionamiento del negocio.
- Comparar escenarios que ayuden a planificar la producción.

## 🧩 Módulos del sistema

### 🧾 TPS — Procesamiento de transacciones

Gestiona las operaciones del día a día. El flujo de ventas relaciona cada producto vendido con su receta para calcular y registrar el consumo de ingredientes en el inventario.

### 📊 MIS — Sistema de información gerencial

Reúne información para supervisar el desempeño operativo. Incluye el registro de mermas y el cálculo de indicadores como unidades desperdiciadas y pérdida económica estimada. La pérdida económica puede estimarse mediante cantidad desperdiciada × costo unitario del producto o insumo, según el modelo implementado.

### 🧠 DSS — Sistema de soporte a decisiones

Apoya la planificación de producción mediante escenarios de demanda. La propuesta contempla comparar una alternativa conservadora (-20 %), una estimación basada en el promedio de ventas de los últimos siete días y una alternativa alta (+20 %).

> **Estado:** Los módulos TPS, MIS y DSS ya cuentan con vistas, rutas e interfaces dentro de esta rama. Aun así, deben completarse las pruebas funcionales de extremo a extremo antes de considerar el sistema listo para producción.

## 💻 Tecnologías

| Tecnología | Uso |
|---|---|
| Python 3.10+ | Lenguaje de programación |
| Django 5.2+ | Framework de aplicación web |
| MongoDB Atlas | Base de datos NoSQL |
| PyMongo | Conexión y operaciones con MongoDB |
| HTML y CSS | Estructura y presentación de interfaces |
| Git y GitHub | Control de versiones y colaboración |

## 📋 Requisitos previos

Antes de comenzar, instala o prepara:

- [Python 3.10 o superior](https://www.python.org/downloads/)
- [Git para Windows](https://git-scm.com/download/win) (en Windows, instala Git y selecciona **“Git from the command line and also from 3rd-party software”** en la configuración del PATH).
- Un editor de código, preferiblemente [Visual Studio Code](https://code.visualstudio.com/)

**Comprobar Git en Windows:** después de instalarlo, cierra y vuelve a abrir PowerShell o la terminal de VS Code y ejecuta:

```powershell
git --version
```

Si aparece un número de versión, Git está disponible. Si PowerShell indica que `git` no se reconoce, revisa que Git esté instalado y agregado al PATH; luego abre una terminal nueva.
- Una cuenta y un clúster en [MongoDB Atlas](https://www.mongodb.com/atlas)

## 🚀 Instalación

### 1. Clonar directamente la rama de PanApp

Antes de clonar, comprueba que Git esté instalado y que PowerShell lo reconozca con `git --version`. Si acabas de instalar Git, cierra y vuelve a abrir la terminal.

Abre PowerShell o una terminal en la carpeta donde quieras guardar el proyecto. Ejecuta:

```bash
git clone -b panapp-django https://github.com/AlexanderC25/ERP-academico.git
cd ERP-academico
```

Este comando descarga el repositorio y deja seleccionada directamente la rama `panapp-django`, por lo que no necesitas cambiar de rama después.

**Importante:** ejecuta el comando desde una carpeta que todavía no contenga otra carpeta llamada `ERP-academico`. Si esa carpeta ya existe, entra en ella y actualízala con `git pull origin panapp-django`, en lugar de volver a clonarla.

### 2. Comprobar la rama

Verifica que estás en la rama correcta:

```bash
git branch
```

La rama activa aparece marcada con un asterisco (`*`) y debe ser `panapp-django`.

### 3. Crear un entorno virtual

```bash
python -m venv .venv
```

Actívalo según tu terminal:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows CMD**
```cmd
.venv\Scripts\activate.bat
```

**Linux / macOS**
```bash
source .venv/bin/activate
```

### 4. Instalar dependencias

Con el entorno virtual activado:

```bash
python -m pip install -r requirements.txt
```

### 5. Crear el archivo de configuración

En la carpeta raíz del proyecto, crea tu archivo local `.env` a partir de la plantilla:

**Windows PowerShell**
```powershell
Copy-Item .env.example .env
```

**Linux / macOS**
```bash
cp .env.example .env
```

Abre `.env` y completa los valores de tu entorno. No uses literalmente los valores de ejemplo:

```env
MONGODB_URI=mongodb+srv://USUARIO:CONTRASENA@TU_CLUSTER.mongodb.net/?retryWrites=true&w=majority
MONGODB_DATABASE=panapp
DJANGO_SECRET_KEY=coloca-una-clave-local-segura
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

Los nombres de las variables deben mantenerse como aparecen en `.env.example`.

## 🍃 Configuración de MongoDB Atlas

1. Ingresa a [MongoDB Atlas](https://www.mongodb.com/atlas) y abre tu proyecto.
2. Verifica que tu clúster esté activo.
3. En **Database Access**, crea o comprueba un usuario de base de datos con los permisos necesarios.
4. En **Network Access**, autoriza la dirección IP desde la que te conectarás.
5. En el clúster, selecciona **Connect → Drivers** y copia la cadena de conexión.
6. Reemplaza el usuario, la contraseña y el nombre del clúster en `MONGODB_URI` dentro de tu archivo local `.env`.
7. Mantén `MONGODB_DATABASE=panapp` para utilizar la base de datos prevista por el proyecto.

**Importante:** la contraseña puede contener caracteres que deben codificarse para una URI. No publiques la cadena de conexión ni la envíes por chats.

Antes de registrar ventas, prepara los datos necesarios en las colecciones utilizadas por la aplicación, como productos, insumos y recetas. El entorno de desarrollo que se había comprobado tenía 1 producto, 5 insumos y 0 recetas; por ello todavía falta completar las recetas para probar el descuento automático.

## 🔁 Sincronizar tus cambios con GitHub

Cuando modifiques el proyecto en tu computadora y quieras actualizar esta rama, abre una terminal en la carpeta que contiene `manage.py` y ejecuta:

```bash
git pull origin panapp-django
git status
git add .
git status
git commit -m "Describe brevemente tus cambios"
git push origin panapp-django
```

- `git pull` descarga los cambios más recientes de GitHub.
- `git status` permite revisar qué archivos cambiaron y qué se va a subir.
- `git add .` prepara los archivos nuevos y modificados.
- `git commit` guarda una versión local de los cambios.
- `git push` publica el commit en GitHub.

Si Git indica que no hay cambios para confirmar, no necesitas crear un commit. Antes de ejecutar `git add .`, comprueba que el archivo `.env` y las carpetas del entorno virtual estén excluidos mediante `.gitignore`. **No subas credenciales ni archivos privados.**

## ▶️ Ejecución

Desde la carpeta que contiene `manage.py`, con el entorno virtual activo y el archivo `.env` configurado, ejecuta:

```bash
python manage.py runserver
```

Abre en el navegador:

[http://127.0.0.1:8000/](http://127.0.0.1:8000/)

Para detener el servidor, vuelve a la terminal y presiona `Ctrl + C`.

## 🔄 Flujo principal de funcionamiento

El flujo esperado para controlar el consumo de ingredientes es:

1. Registrar los insumos y sus existencias.
2. Registrar los productos que ofrece la panadería.
3. Definir la receta y las cantidades de ingredientes de cada producto.
4. Registrar una venta.
5. Calcular el consumo de ingredientes a partir de los productos vendidos y sus recetas.
6. Registrar los movimientos y actualizar las existencias del inventario.

Este flujo debe probarse con datos de ejemplo antes de utilizarse con información real.

## 🧪 Datos de prueba orientativos

Los siguientes documentos son ejemplos conceptuales para preparar datos de prueba en MongoDB. **Adapta los nombres de campos y relaciones al esquema que utiliza el código actual**; no los insertes directamente sin comprobar el modelo de datos.

**Producto**
```javascript
{
  codigo: "PAN001",
  nombre: "Pan tradicional",
  precio: 0.25,
  costo_unitario: 0.10,
  activo: true
}
```

**Insumo**
```javascript
{
  codigo: "HAR001",
  nombre: "Harina",
  unidad: "kg",
  stock: 30,
  costo_unitario: 1.20
}
```

**Receta**
```javascript
{
  producto_codigo: "PAN001",
  insumo_codigo: "HAR001",
  cantidad: 0.05
}
```

Con los datos de ejemplo se puede preparar una prueba controlada: registrar una venta de pan tradicional, verificar el cálculo de harina consumida según la receta y confirmar que el inventario se actualice correctamente.

## 📁 Estructura del proyecto

La estructura puede evolucionar a medida que se implementen los módulos:

```text
ERP-academico/
├── config/                 # Configuración principal de Django
├── panaderia/              # Lógica y conexión de la aplicación
├── docs/                   # Documentación técnica
├── templates/              # Plantillas HTML
├── static/                 # Archivos estáticos
├── .env.example            # Plantilla de variables de entorno
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md               # Documentación principal de PanApp
```

## 🔐 Seguridad

- **Nunca** subas el archivo `.env` al repositorio.
- No publiques usuarios, contraseñas ni cadenas de conexión de MongoDB.
- Utiliza `.env.example` únicamente como plantilla, sin credenciales reales.
- Mantén `DEBUG=True` solo en desarrollo local; para despliegues configura un entorno seguro.
- No reutilices claves secretas entre entornos.

## 🚧 Estado del proyecto

PanApp se encuentra en etapa de desarrollo y validación. El avance de los módulos debe actualizarse conforme se completen y prueben sus funcionalidades.

| Componente | Situación |
|---|---|
| Estructura inicial Django | Creada |
| Plantilla de configuración `.env.example` | Disponible |
| Conexión con MongoDB Atlas | Implementada mediante PyMongo; requiere `.env` local |
| Gestión de productos (CRUD) | Implementada en la aplicación |
| Gestión de insumos e inventario | Implementada en la aplicación |
| Gestión de recetas | Implementada en la aplicación |
| TPS — Registro de ventas y descuento de ingredientes | Implementado; pendiente prueba integral de inventario |
| MIS — Registro de mermas e indicadores | Implementado; pendiente validación de resultados |
| DSS — Escenarios de planificación de producción | Implementado; pendiente validación con datos reales |
| Datos de prueba completos y recetas | Pendientes de cargar y comprobar |

## 📚 Documentación técnica

- [Modelo de datos](docs/modelo_datos.md)
- [Proceso del sistema (BPMN)](docs/bpmn.md)

## 👥 Equipo de desarrollo

- David Hernández
- Sebastián Boada
- Nicolás Centeno

## 📌 Repositorio

- **Proyecto:** [AlexanderC25/ERP-academico](https://github.com/AlexanderC25/ERP-academico)
- **Rama de desarrollo:** `panapp-django`

---

<p align="center">
  🥐 <strong>PanApp — Horneando una gestión más inteligente.</strong>
</p>
