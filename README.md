# Módulo 4 - Biblioteca personal con MongoDB y PyMongo

## Descripción del proyecto
Este proyecto es una aplicación de línea de comandos en Python para administrar una biblioteca personal utilizando **MongoDB** como base de datos no relacional y **PyMongo** como cliente oficial.

Cada libro se almacena como un **documento JSON** dentro de una colección de MongoDB.

## Funcionalidades
- Agregar nuevo libro
- Actualizar información de un libro
- Eliminar libro existente
- Ver listado de libros
- Buscar libros por título, autor o género
- Salir del programa

## Estructura del proyecto
```text
Modulo-4/
├── app.py
├── database.py
├── requirements.txt
├── .env.example
├── .gitignore
├── ejemplo_documento.json
├── README.md
├── entrega_plataforma.txt
└── pasos_para_subir_a_github.md
```

## Requisitos previos
- Python 3.10 o superior
- MongoDB local **o** una cuenta de MongoDB Atlas
- pip

## Instalación de dependencias de Python
En la carpeta del proyecto ejecuta:

```bash
pip install -r requirements.txt
```

## Opción A: usar MongoDB local
### Windows
1. Descarga **MongoDB Community Server** desde el sitio oficial de MongoDB.
2. Ejecuta el instalador.
3. Mantén la instalación por defecto y permite que MongoDB se instale como servicio.
4. Finaliza la instalación.
5. Verifica que el servicio esté ejecutándose.
6. Usa la cadena de conexión local por defecto:

```env
MONGODB_URI=mongodb://localhost:27017/
```

### Verificación rápida
Si tienes `mongosh`, puedes probar la conexión con:

```bash
mongosh
```

Si abre la consola de MongoDB, tu instalación local está funcionando.

## Opción B: usar MongoDB Atlas
1. Crea una cuenta en MongoDB Atlas.
2. Crea un clúster.
3. Crea un usuario de base de datos.
4. Autoriza tu dirección IP o usa acceso temporal para pruebas.
5. Copia la cadena de conexión.
6. Sustituye la variable `MONGODB_URI` en tu archivo `.env`.

Ejemplo de URI de Atlas:

```env
MONGODB_URI=mongodb+srv://USUARIO:CLAVE@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
```

## Configuración de la conexión
1. Copia el archivo `.env.example` y renómbralo a `.env`.
2. Edita el archivo `.env` con tus datos reales.

Ejemplo para conexión local:

```env
MONGODB_URI=mongodb://localhost:27017/
MONGODB_DATABASE=biblioteca_personal
MONGODB_COLLECTION=libros
```

## Estructura esperada del documento
Cada libro se almacena con esta estructura:

```json
{
  "titulo": "Cien años de soledad",
  "autor": "Gabriel García Márquez",
  "genero": "Novela",
  "estado_lectura": "leido"
}
```

## Ejemplos de entradas válidas
### Agregar libro
- Título: `1984`
- Autor: `George Orwell`
- Género: `Ciencia ficción`
- Estado de lectura: `leido`

### Agregar libro no leído
- Título: `Don Quijote de la Mancha`
- Autor: `Miguel de Cervantes`
- Género: `Novela`
- Estado de lectura: `no leido`

## Ejecución del programa
En la carpeta del proyecto ejecuta:

```bash
python app.py
```

## Validaciones y manejo de errores incluidos
La aplicación maneja casos comunes como:
- error de conexión a MongoDB
- campos vacíos
- documentos con estructura inválida
- ID con formato incorrecto
- búsquedas sin resultados
- actualizaciones sin cambios válidos

## Nota sobre el identificador
MongoDB genera automáticamente un campo `_id` para cada documento. La aplicación lo muestra en pantalla para poder actualizar o eliminar libros por su identificador.

## Archivos importantes
- `app.py`: menú principal y flujo de la aplicación
- `database.py`: conexión a MongoDB y operaciones CRUD
- `requirements.txt`: dependencias del proyecto
- `.env.example`: ejemplo de configuración
- `ejemplo_documento.json`: ejemplo del documento esperado

## Comando recomendado para Windows
Si `python` no funciona en tu equipo, prueba:

```bash
py app.py
```
