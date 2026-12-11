# 🥐 PanApp | Gestión inteligente para Bakehouse & Co.

<p align="center">
  <strong>Un sistema de gestión para conectar ventas, inventario y producción en una panadería.</strong>
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white">
  <img alt="Django" src="https://img.shields.io/badge/Django-5.2%2B-092E20?logo=django&logoColor=white">
  <img alt="MongoDB" src="https://img.shields.io/badge/MongoDB-Local%20%2F%20Atlas-47A248?logo=mongodb&logoColor=white">
  <img alt="Estado" src="https://img.shields.io/badge/Estado-Prototipo%20validado-success">
</p>

**PanApp** es una aplicación web tipo ERP desarrollada para **Bakehouse & Co.** Su objetivo es centralizar información y apoyar la administración diaria de una panadería: desde el registro de ventas y el control de ingredientes hasta el análisis de mermas y la planificación de producción.

El proyecto pues utiliza **Django** para la aplicación web y **MongoDB local (predeterminado) o Atlas (opcional)** como base de datos, conectada mediante **PyMongo**.

---

## 📑 Tabla de contenidos

- [Objetivo](#-objetivo)
- [Módulos del sistema](#-módulos-del-sistema)
- [Tecnologías](#-tecnologías)
- [Requisitos previos](#-requisitos-previos)
- [Instalación y ejecución automática en Windows](#-instalación-y-ejecución-automática-en-windows)
- [Instalación manual](#-instalación-manual)
- [Configuración de MongoDB Atlas](#-configuración-de-mongodb-atlas)
- [Ejecución manual](#-ejecución-manual)
- [Flujo principal](#-flujo-principal-de-funcionamiento)
- [Demostración](#-demostración-paso-a-paso)
- [Sincronizar tus cambios con GitHub](#-sincronizar-tus-cambios-con-github)
- [Solución de problemas](#-solución-de-problemas)
- [Estructura del proyecto](#-estructura-del-proyecto)
- [Seguridad](#-seguridad)
- [Estado del proyecto](#-estado-del-proyecto)
- [Documentación](#-documentación-técnica)
- [Equipo](#-equipo-de-desarrollo)
- [Repositorio](#-repositorio)

## 🎯 Objetivo

Mejorar el control operativo de Bakehouse & Co. mediante una herramienta que permita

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

Reúne información para supervisar el desempeño operativo. Incluye el registro de mermas y el cálculo de indicadores como unidades desperdiciadas y pérdida económica estimada. La pérdida económica se estima mediante cantidad desperdiciada × costo unitario del producto.

## 🔎 Análisis del sistema de información

**Problema.** Cuando las ventas, el inventario y las mermas se registran por separado, es difícil saber cuántos ingredientes quedan después de cada venta y cuánto dinero se pierde en productos que no se venden. Sin eso, no hay una base clara para decidir cuánto producir al día siguiente.

**Usuarios y necesidades.**

| Usuario | Qué necesita saber | Dónde lo obtiene |
|---|---|---|
| Vendedor | Qué productos están activos, a qué precio y si hay insumos para vender | Productos, Ventas, Inventario |
| Administrador | Cuánto queda de cada insumo, cuánto se pierde en mermas y cuántas unidades producir | Inventario, Mermas (MIS), Producción (DSS) |

**Por qué un ERP.** La receta indica qué insumos consume cada venta, el historial de ventas sirve para estimar la demanda y el costo del producto sirve para valorar las mermas. Los tres módulos comparten el código del producto, el código del insumo y el identificador de la venta.

**Seguimiento de un dato (PAN-001).** En el TPS, la venta de 10 unidades descuenta insumos y guarda un movimiento por cada uno con el identificador de la venta. En el MIS, una unidad no vendida se registra como merma y se valora con el costo unitario del producto ($0,25). En el DSS, las ventas de los últimos siete días forman el promedio diario que, con factor 1,5, da escenarios de 2, 2 y 3 unidades.

**Efecto e impacto.** Cada venta cambia las existencias y el cambio se rastrea hasta la venta que lo originó. Para medir el impacto servirían las unidades desperdiciadas y la pérdida económica del MIS comparadas entre semanas, y la diferencia entre lo que sugirió el DSS y lo vendido al día siguiente. Hoy el MIS muestra los 100 registros más recientes y no filtra por fechas.
### 🧠 DSS — Sistema de soporte a decisiones

Apoya la planificación de producción mediante escenarios de demanda. La propuesta contempla comparar una alternativa conservadora (-20 %), una estimación basada en el promedio de ventas de los últimos siete días y una alternativa alta (+20 %).

> **Estado:** Prototipo académico con pruebas funcionales manuales de ventas, inventario, recetas, mermas y escenarios DSS. No constituye una certificación para producción.

## 💻 Tecnologías

| Tecnología | Uso |
|---|---|
| Python 3.10+ | Lenguaje de programación |
| Django 5.2+ | Framework de aplicación web |
| MongoDB local / Atlas | Base de datos NoSQL |
| PyMongo | Conexión y operaciones con MongoDB |
| HTML y CSS | Estructura y presentación de interfaces |
| Git y GitHub | Control de versiones y colaboración |
| SQLite | Base de datos para los componentes internos de Django |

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
- [MongoDB Community Server](https://www.mongodb.com/try/download/community) para el modo local. En Windows, instala como servicio y comprueba que esté iniciado. Atlas es opcional.

## 🚀 Instalación y ejecución automática en Windows

PanApp incorpora un archivo `iniciar.bat` que automatiza la instalación de los requisitos y el arranque del sistema.

### Requisitos previos

- Windows 10 u 11 compatible con MongoDB.
- Conexión a Internet para la primera instalación.
- Administrador de paquetes WinGet.
- Permisos de administrador cuando sean solicitados.

### Primera ejecución

1. Descargar el proyecto desde GitHub mediante **Code → Download ZIP**.
2. Extraer completamente el archivo ZIP.
3. Abrir la carpeta que contiene `manage.py`.
4. Hacer doble clic en `iniciar.bat`.
5. Aceptar los permisos de instalación cuando sean solicitados.
6. Esperar a que finalice la configuración y se abra PanApp en el navegador. Si el instalador solicita volver a ejecutar el archivo, hacerlo.

El archivo automatiza las siguientes tareas:

- Detección e instalación de Python.
- Creación del entorno virtual.
- Instalación de las dependencias.
- Detección e instalación de MongoDB Community Server.
- Configuración de la conexión local.
- Aplicación de las migraciones de Django.
- Carga de datos de demostración cuando la base está vacía.
- Inicio del servidor y apertura del navegador.

### Ejecuciones posteriores

Una vez instalado el sistema, únicamente se debe hacer doble clic en `iniciar.bat`.

PanApp estará disponible en:

http://127.0.0.1:8000/

El sistema puede funcionar sin conexión a Internet utilizando MongoDB local.

### Persistencia de datos

Los datos registrados se conservan en MongoDB local incluso después de cerrar el programa o apagar la computadora. La carga de demostración no sobrescribe los registros existentes.

### Cierre del sistema

Para detener PanApp, cerrar la ventana del servidor o presionar `Ctrl + C`.

### Solución de problemas

Si MongoDB no inicia, comprobar el servicio MongoDB mediante `services.msc` y configurar su tipo de inicio como automático.

Si faltan requisitos, comprobar la conexión a Internet, la disponibilidad de WinGet y los permisos de instalación.

## 📦 Instalación manual

### 1. Descargar PanApp

Puedes [descargar el ZIP de la rama main](https://github.com/AlexanderC25/ERP-academico/archive/refs/heads/main.zip), extraerlo y abrir la carpeta que contiene manage.py en VS Code. Si eliges ZIP, omite los pasos de clonado y comprobación de rama y continúa en el paso 2. Para colaborar y recibir actualizaciones, se recomienda Git.

**Opción Git:**

Antes de clonar, comprueba que Git esté instalado y que PowerShell lo reconozca con `git --version`. Si acabas de instalar Git, cierra y vuelve a abrir la terminal.

Abre PowerShell o una terminal en la carpeta donde quieras guardar el proyecto. Ejecuta:

```bash
git clone -b main https://github.com/AlexanderC25/ERP-academico.git
cd ERP-academico
```

Este comando descarga el repositorio y deja seleccionada directamente la rama `main`, por lo que no necesitas cambiar de rama después.

**Importante:** ejecuta el comando desde una carpeta que todavía no contenga otra carpeta llamada `ERP-academico`. Si esa carpeta ya existe, entra en ella y actualízala con `git pull origin main`, en lugar de volver a clonarla.

### 2. Crear un entorno virtual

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

### 3. Instalar dependencias

Con el entorno virtual activado:

```bash
python -m pip install -r requirements.txt
```

### 4. Crear el archivo de configuración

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

### Comprobación opcional

Ejecuta `git branch`. Si ves `* main`, estás en la rama correcta.

## 🍃 Configuración de MongoDB Atlas

**Opcional:** cambia `MONGODB_MODE=atlas` en `.env` para usar la nube. Los datos locales y de Atlas son independientes; no se sincronizan automáticamente.

1. Ingresa a [MongoDB Atlas](https://www.mongodb.com/atlas) y abre tu proyecto.
2. Verifica que tu clúster esté activo.
3. En **Database Access**, crea o comprueba un usuario de base de datos con los permisos necesarios.
4. En **Network Access**, autoriza la dirección IP desde la que te conectarás.
5. En el clúster, selecciona **Connect → Drivers** y copia la cadena de conexión.
6. Reemplaza el usuario, la contraseña y el nombre del clúster en `MONGODB_URI` dentro de tu archivo local `.env`.
7. Mantén `MONGODB_DATABASE=panapp` para utilizar la base de datos prevista por el proyecto.

**Importante:** la contraseña puede contener caracteres que deben codificarse para una URI. No publiques la cadena de conexión ni la envíes por chats.

Cada integrante puede utilizar su propio clúster y registrar datos desde la interfaz. Si el equipo comparte un clúster, solicita al administrador un usuario autorizado por un canal seguro y la autorización de tu IP. Los datos de MongoDB no se descargan al clonar el repositorio.

## 💻 Ejecución manual

En Windows, después de instalar los requisitos e iniciar MongoDB, puedes abrir `iniciar.bat` con doble clic. También puedes ejecutar manualmente desde la carpeta que contiene `manage.py`, con el entorno virtual activo:

```bash
python manage.py migrate
python manage.py check
python manage.py runserver
```

Las migraciones preparan SQLite para los componentes internos de Django; los datos operativos permanecen en MongoDB.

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

Este flujo se comprobó manualmente con una venta de 10 panes de mantequilla y el descuento correspondiente de cuatro ingredientes.

## 🧪 Demostración paso a paso

Si no ejecutaste `cargar_demo.py`, registra estos datos desde la interfaz en una base de pruebas vacía (no es necesario insertar documentos manualmente en Atlas).

**Inventario**

| Código | Insumo | Unidad | Existencia | Costo unitario |
|---|---|---|---:|---:|
| INS-001 | Harina | kg | 60 | 1.20 |
| INS-002 | Azúcar | kg | 30 | 1.10 |
| INS-003 | Huevos | unidad | 200 | 0.15 |
| INS-004 | Mantequilla | kg | 15 | 4.50 |
| INS-005 | Levadura | kg | 5 | 6.00 |

**Productos:** registra Pan de mantequilla con un código único, precio de venta de $0.50 y costo unitario de $0.25.

**Recetas:** asocia al producto harina (0.100 kg), azúcar (0.020 kg), mantequilla (0.030 kg) y levadura (0.005 kg), por unidad.

**Ventas:** registra 10 unidades. El total esperado es $5.00.

| Insumo | Existencia esperada después de la venta |
|---|---:|
| Harina | 59 kg |
| Azúcar | 29.8 kg |
| Huevos | 200 unidades |
| Mantequilla | 14.7 kg |
| Levadura | 4.95 kg |

**Mermas y MIS:** registra una unidad no vendida. La pérdida esperada es $0.25 y el indicador de unidades desperdiciadas es 1.

**Producción DSS:** con únicamente esa venta dentro de los últimos siete días, introduce un factor de demanda de 1.5. El promedio diario es 1.43 y los escenarios esperados son 2, 2 y 3 unidades (conservador, estimado y alto). Los tres escenarios se calculan sobre el promedio sin redondear multiplicado por el factor; se redondea al final.

### Caso de excepción: stock insuficiente

Con los datos de la demostración, intenta vender **700 unidades** de Pan de mantequilla. La receta necesitaría 70 kg de harina y solo hay 60 kg.

Resultado esperado: la venta se rechaza con el mensaje `Stock insuficiente: INS-001. Venta cancelada.`, no se guarda ninguna venta y las existencias no cambian.

Otra excepción: vender un producto sin receta registrada muestra `El producto no tiene receta registrada.` y tampoco guarda la venta.

> El costo unitario del producto de esta demostración se introduce como dato de prueba; no se afirma que sea el costo calculado de sus ingredientes.

## 🔁 Sincronizar tus cambios con GitHub

Cuando modifiques el proyecto en tu computadora y quieras actualizar esta rama, abre una terminal en la carpeta que contiene `manage.py` y ejecuta:

```bash
git pull origin main
git status
git add .
git status
git commit -m "Describe brevemente tus cambios"
git push origin main
```

- `git pull` descarga los cambios más recientes de GitHub.
- `git status` permite revisar qué archivos cambiaron y qué se va a subir.
- `git add .` prepara los archivos nuevos y modificados.
- `git commit` guarda una versión local de los cambios.
- `git push` publica el commit en GitHub.

Si Git indica que no hay cambios para confirmar, no necesitas crear un commit. Antes de ejecutar `git add .`, comprueba que el archivo `.env` y las carpetas del entorno virtual estén excluidos mediante `.gitignore`. **No subas credenciales ni archivos privados.**

## 🔧 Solución de problemas

| Problema | Solución |
|---|---|
| PowerShell bloquea la activación | Usa directamente `.\.venv\Scripts\python.exe` en lugar de `python` en los comandos de instalación, migración y ejecución. |
| No se encuentra Django | Instala las dependencias con el Python del entorno virtual. |
| MongoDB local no conecta | Comprueba que el servicio MongoDB esté iniciado y escuche en 127.0.0.1:27017. |
| Falta MONGODB_URI (modo Atlas) | Comprueba que el archivo se llame exactamente `.env` y esté junto a manage.py. |
| Error de conexión a Atlas | Revisa IP autorizada, usuario, contraseña, clúster y conexión a Internet. |
| No aparecen productos o recetas | Registra productos e insumos en la base configurada antes de crear recetas. |
| Puerto 8000 ocupado | Ejecuta `python manage.py runserver 8001` y abre http://127.0.0.1:8001/. |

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

| Componente | Situación |
|---|---|
| Django y conexión MongoDB Atlas | Implementados |
| Modo local y lanzador Windows | Implementados; pendientes de prueba en una instalación real |
| Productos, inventario y recetas | Probados manualmente |
| TPS: ventas y descuento de ingredientes | Prueba manual satisfactoria |
| MIS: registro de mermas | Registro manual comprobado |
| DSS: escenarios de demanda | Prueba manual satisfactoria con factor 1.5 |
| Decimales de inventario y DSS | Correcciones publicadas |
| Pruebas exhaustivas y despliegue de producción | No certificados |

## 📚 Documentación técnica

- [Modelo de datos](docs/modelo_datos.md)
- [Proceso del sistema (BPMN)](docs/bpmn.md)

## 👥 Equipo de desarrollo

| Integrante | Rol | Tareas asignadas | Aporte realizado | Evidencia |
|---|---|---|---|---|
| Sebastián Boada | Desarrollador | Mejorar las pantallas de ventas, mermas y producción, y ajustar el panel principal | Actualizó las plantillas de Ventas (TPS), Mermas (MIS) y Producción (DSS) y agregó el manejo de errores de conexión a MongoDB en el panel principal. Unos 40 commits en dos tandas. | [Commits](https://github.com/AlexanderC25/ERP-academico/commits/main/?author=Chevostian-Z) |
| Nicolás Centeno | Desarrollador | Módulos de productos, inventario y recetas, e instalación y arranque del sistema | Módulos de productos (con edición y desactivación), inventario y recetas con sus validaciones; modo MongoDB local con datos de demostración; `iniciar.bat` con selector local/Atlas; inicio de sesión con roles | [Commits](https://github.com/AlexanderC25/ERP-academico/commits?author=AlexanderC25) |
| David Hernández | Desarrollador (interfaz y documentación) | Estilo visual, BPMN y pruebas unitarias | Hoja de estilos (unos 20 commits), numeración del BPMN, pruebas de `numero_valido` y `cantidad_entera_positiva`, README, `.gitignore`, `.env.example` y `requirements.txt` | [Commits](https://github.com/AlexanderC25/ERP-academico/commits?author=DviZaak) |

### Cómo se revisó e integró el trabajo

El trabajo se integró en la rama `main` mediante pull requests (del #3 al #10). Los pull requests #9 y #10, de la rama `mejoras-panapp-2`, los fusionó Sebastián Boada.

## 📌 Repositorio

- **Proyecto:** [AlexanderC25/ERP-academico](https://github.com/AlexanderC25/ERP-academico)
- **Rama de desarrollo:** `main`

---

<p align="center">
  🥐 <strong>PanApp — Horneando una gestión más inteligente.</strong>
</p>
