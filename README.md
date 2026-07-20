#  SPA Tienda Gamer - Evaluación 3

**Alumno:** Cristóbal Exequiel Delgado Bahamonde  
**Sección:** C1  
**Tema:** Tema 32 - Tienda gamer  

## Descripción del Proyecto
Esta es una aplicación web tipo SPA (Single Page Application) desarrollada con React y Vite . Su objetivo es gestionar los pedidos de una Tienda Gamer. La aplicación consume una API externa para mostrar el catálogo de productos disponibles y permite al usuario administrar sus propios pedidos (Crear, Leer, Editar y Eliminar) guardando la información directamente en su navegador mediante Local Storage, logrando que los datos sobrevivan al actualizar la página (F5) .

## Instrucciones para correr el proyecto en local

Para que la aplicación funcione correctamente, se deben levantar tanto el servidor Backend (API) como el Frontend (React).

### Paso 1: Levantar la API (Backend)
1. Abrir una terminal y navegar hasta la carpeta de la API.
2. Crear y activar el entorno virtual :
   - `python -m venv .venv`
   - `.\.venv\Scripts\activate`
3. Instalar las dependencias:
   - `pip install -r requirements.txt`
4. Ejecutar el servidor:
   - `uvicorn main:app --host 0.0.0.0 --port 8000`

### Paso 2: Levantar la SPA (Frontend)
1. Abrir una nueva terminal y navegar a la carpeta del proyecto en React (`cr3-main`).
2. Instalar los módulos de Node (solo la primera vez):
   - `npm install`
3. Iniciar el servidor de desarrollo de Vite :
   - `npm run dev`
4. Abrir en el navegador el enlace local proporcionado (generalmente http://localhost:5173).

##  Uso de IA

Durante el desarrollo de esta evaluación, utilicé herramientas de Inteligencia Artificial (como GitHub Copilot y asistentes conversacionales) como apoyo para entender errores en la consola y estructurar mi código [6]. 

**¿Qué aprendí gracias a este apoyo?**
* **El uso de entornos virtuales (.venv):** Aprendí que para iniciar la API es necesario crear un "ambiente virtual" que funciona como una caja cerrada . Esto evita generar conflictos al instalar librerías directamente en el sistema de mi equipo y permite que el backend corra correctamente en local.
* **El funcionamiento del Local Storage:** Comprendí que esta herramienta guarda la información (como el CRUD de mis pedidos) directamente en la memoria del navegador . Esto es vital para cumplir el requisito de persistencia de datos y que no se borren al presionar F5 .
* **El motor Vite:** Aprendí que mi proyecto base está construido sobre Vite [1] (que significa "rápido" en francés). Descubrí que es la herramienta estructural encargada de empaquetar mi código de React y levantar el servidor local (`npm run dev`) casi al instante para visualizar los cambios en tiempo real .
```
