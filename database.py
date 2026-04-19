from __future__ import annotations

import os
from typing import Any

from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.errors import ConnectionFailure, ConfigurationError, PyMongoError
from pymongo.server_api import ServerApi
from bson import ObjectId
from bson.errors import InvalidId


load_dotenv()


ESTADOS_VALIDOS = {"leido", "no leido"}


class BibliotecaMongo:
    def __init__(self) -> None:
        self.uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
        self.db_name = os.getenv("MONGODB_DATABASE", "biblioteca_personal")
        self.collection_name = os.getenv("MONGODB_COLLECTION", "libros")
        self.client: MongoClient | None = None
        self.collection: Collection | None = None

    def conectar(self) -> None:
        try:
            # server_api es útil para Atlas y no afecta el uso básico local.
            self.client = MongoClient(self.uri, server_api=ServerApi("1"))
            self.client.admin.command("ping")
            self.collection = self.client[self.db_name][self.collection_name]
            self.collection.create_index([("titulo", 1)])
            self.collection.create_index([("autor", 1)])
            self.collection.create_index([("genero", 1)])
        except (ConnectionFailure, ConfigurationError, PyMongoError) as exc:
            raise RuntimeError(f"No fue posible conectar a MongoDB: {exc}") from exc

    def cerrar(self) -> None:
        if self.client is not None:
            self.client.close()

    def _asegurar_conexion(self) -> Collection:
        if self.collection is None:
            raise RuntimeError("La colección no está disponible. Verifica la conexión a MongoDB.")
        return self.collection

    @staticmethod
    def validar_texto(valor: str, nombre_campo: str) -> str:
        valor = valor.strip()
        if not valor:
            raise ValueError(f"El campo '{nombre_campo}' no puede estar vacío.")
        return valor

    @staticmethod
    def normalizar_estado(estado: str) -> str:
        estado_normalizado = estado.strip().lower()
        equivalencias = {
            "leido": "leido",
            "leído": "leido",
            "si": "leido",
            "sí": "leido",
            "1": "leido",
            "no leido": "no leido",
            "no leído": "no leido",
            "no": "no leido",
            "0": "no leido",
        }
        if estado_normalizado not in equivalencias:
            raise ValueError("Estado de lectura inválido. Usa 'leido' o 'no leido'.")
        return equivalencias[estado_normalizado]

    @staticmethod
    def validar_documento(documento: dict[str, Any]) -> bool:
        campos_requeridos = {"titulo", "autor", "genero", "estado_lectura"}
        return campos_requeridos.issubset(documento.keys())

    def agregar_libro(self, titulo: str, autor: str, genero: str, estado_lectura: str) -> str:
        coleccion = self._asegurar_conexion()

        documento = {
            "titulo": self.validar_texto(titulo, "titulo"),
            "autor": self.validar_texto(autor, "autor"),
            "genero": self.validar_texto(genero, "genero"),
            "estado_lectura": self.normalizar_estado(estado_lectura),
        }

        if not self.validar_documento(documento):
            raise ValueError("El documento del libro no tiene la estructura esperada.")

        try:
            resultado = coleccion.insert_one(documento)
            return str(resultado.inserted_id)
        except PyMongoError as exc:
            raise RuntimeError(f"No se pudo guardar el libro: {exc}") from exc

    def listar_libros(self) -> list[dict[str, Any]]:
        coleccion = self._asegurar_conexion()
        try:
            return list(coleccion.find().sort("titulo", 1))
        except PyMongoError as exc:
            raise RuntimeError(f"No se pudo obtener el listado de libros: {exc}") from exc

    def buscar_libros(self, campo: str, termino: str) -> list[dict[str, Any]]:
        coleccion = self._asegurar_conexion()
        campo = campo.strip().lower()
        if campo not in {"titulo", "autor", "genero"}:
            raise ValueError("Solo se puede buscar por titulo, autor o genero.")

        termino = self.validar_texto(termino, "termino de búsqueda")

        try:
            filtro = {campo: {"$regex": termino, "$options": "i"}}
            return list(coleccion.find(filtro).sort("titulo", 1))
        except PyMongoError as exc:
            raise RuntimeError(f"No se pudo realizar la búsqueda: {exc}") from exc

    def obtener_libro_por_id(self, libro_id: str) -> dict[str, Any] | None:
        coleccion = self._asegurar_conexion()
        try:
            return coleccion.find_one({"_id": ObjectId(libro_id)})
        except InvalidId as exc:
            raise ValueError("El ID ingresado no tiene un formato válido.") from exc
        except PyMongoError as exc:
            raise RuntimeError(f"No se pudo consultar el libro: {exc}") from exc

    def actualizar_libro(self, libro_id: str, campos: dict[str, str]) -> bool:
        coleccion = self._asegurar_conexion()
        actualizaciones: dict[str, str] = {}

        for clave, valor in campos.items():
            if valor is None:
                continue

            valor = valor.strip()
            if valor == "":
                continue

            if clave in {"titulo", "autor", "genero"}:
                actualizaciones[clave] = self.validar_texto(valor, clave)
            elif clave == "estado_lectura":
                actualizaciones[clave] = self.normalizar_estado(valor)

        if not actualizaciones:
            raise ValueError("No se proporcionaron cambios válidos para actualizar.")

        try:
            resultado = coleccion.update_one(
                {"_id": ObjectId(libro_id)},
                {"$set": actualizaciones},
            )
            return resultado.modified_count > 0
        except InvalidId as exc:
            raise ValueError("El ID ingresado no tiene un formato válido.") from exc
        except PyMongoError as exc:
            raise RuntimeError(f"No se pudo actualizar el libro: {exc}") from exc

    def eliminar_libro(self, libro_id: str) -> bool:
        coleccion = self._asegurar_conexion()
        try:
            resultado = coleccion.delete_one({"_id": ObjectId(libro_id)})
            return resultado.deleted_count > 0
        except InvalidId as exc:
            raise ValueError("El ID ingresado no tiene un formato válido.") from exc
        except PyMongoError as exc:
            raise RuntimeError(f"No se pudo eliminar el libro: {exc}") from exc


def formatear_libro(libro: dict[str, Any]) -> str:
    if not libro:
        return "Documento vacío o inválido."

    identificador = str(libro.get("_id", "(sin id)"))
    titulo = libro.get("titulo", "(titulo faltante)")
    autor = libro.get("autor", "(autor faltante)")
    genero = libro.get("genero", "(genero faltante)")
    estado = libro.get("estado_lectura", "(estado faltante)")

    return (
        f"ID: {identificador}\n"
        f"Título: {titulo}\n"
        f"Autor: {autor}\n"
        f"Género: {genero}\n"
        f"Estado de lectura: {estado}"
    )
