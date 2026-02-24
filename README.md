# Lista de Tareas (Flask App)

Esta es una aplicación web sencilla para la gestión de listas de tareas, construida con Python, Flask y Flask-SQLAlchemy (SQLite).

## Requisitos previos

Para poder desplegar y ejecutar esta aplicación en otro equipo, necesitarás tener instalado:

- **Python 3.8+** (Asegúrate de marcar "Add Python to PATH" durante la instalación si estás en Windows).
- **Git** (Opcional, si vas a clonar el repositorio, en su defecto puedes descargar el código fuente en un ZIP).

## Instrucciones de Despliegue

Sigue estos pasos para poner en marcha la aplicación en un entorno local:

### 1. Clonar o descargar el proyecto
Si usas Git, abre tu terminal y clona el proyecto en la carpeta deseada:
```bash
git clone <URL_DEL_REPOSITORIO>
cd lista-tareas
```
*(Si lo has descargado en ZIP, simplemente descomprímelo y abre una terminal dentro de la carpeta `lista-tareas`)*.

### 2. Crear un entorno virtual
Es una buena práctica usar un entorno virtual para aislar las dependencias del proyecto de tu sistema global.
```bash
python -m venv env
```

### 3. Activar el entorno virtual
Dependiendo de tu sistema operativo, el comando para activar el entorno es diferente:

- **En Windows (PowerShell/CMD):**
  ```powershell
  .\env\Scripts\activate
  ```
- **En Linux / macOS:**
  ```bash
  source env/bin/activate
  ```
*(Sabrás que está activado porque aparecerá `(env)` al principio de la línea en tu terminal).*

### 4. Instalar las dependencias
Con el entorno virtual activado, instala todas las librerías necesarias ejecutando:
```bash
pip install -r requirements.txt
```

### 5. Iniciar la aplicación
La base de datos (SQLite) se creará automáticamente la primera vez que se inicie la aplicación si no existe. Para arrancar el servidor web local, usa el siguiente comando:
```bash
python run.py
```

### 6. Acceder a la aplicación
Una vez que veas en la consola que el servidor está corriendo (mostrará algo como `* Running on http://127.0.0.1:5000`), abre tu navegador web favorito y visita:

👉 [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Notas adicionales
- La base de datos es local y utiliza **SQLite**. Toda la información de los usuarios y las tareas se guardará automáticamente en una carpeta oculta `instance/tareas.db` (creada por Flask al instante).
- Al ser un servidor de desarrollo local, la aplicación solo será accesible desde tu propio equipo a menos que se configure específicamente para la red.
