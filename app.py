from __future__ import annotations

from database import BibliotecaMongo, formatear_libro


def mostrar_menu() -> None:
    print("\n=== BIBLIOTECA PERSONAL CON MONGODB ===")
    print("1. Agregar nuevo libro")
    print("2. Actualizar información de un libro")
    print("3. Eliminar libro existente")
    print("4. Ver listado de libros")
    print("5. Buscar libros")
    print("6. Salir")


def pausar() -> None:
    input("\nPresione Enter para continuar...")


def agregar_libro(biblioteca: BibliotecaMongo) -> None:
    print("\n--- Agregar nuevo libro ---")
    titulo = input("Título: ")
    autor = input("Autor: ")
    genero = input("Género: ")
    estado = input("Estado de lectura (leido / no leido): ")

    try:
        libro_id = biblioteca.agregar_libro(titulo, autor, genero, estado)
        print(f"\nLibro guardado correctamente. ID generado: {libro_id}")
    except Exception as exc:
        print(f"\nError: {exc}")


def listar_libros(biblioteca: BibliotecaMongo) -> None:
    print("\n--- Listado de libros ---")
    try:
        libros = biblioteca.listar_libros()
        if not libros:
            print("No hay libros registrados.")
            return

        for indice, libro in enumerate(libros, start=1):
            print(f"\nLibro #{indice}")
            print(formatear_libro(libro))
            print("-" * 40)
    except Exception as exc:
        print(f"\nError: {exc}")


def buscar_libros(biblioteca: BibliotecaMongo) -> None:
    print("\n--- Buscar libros ---")
    print("Puede buscar por: titulo, autor o genero")
    campo = input("Campo: ")
    termino = input("Término de búsqueda: ")

    try:
        resultados = biblioteca.buscar_libros(campo, termino)
        if not resultados:
            print("No se encontraron resultados para la búsqueda realizada.")
            return

        for indice, libro in enumerate(resultados, start=1):
            print(f"\nResultado #{indice}")
            print(formatear_libro(libro))
            print("-" * 40)
    except Exception as exc:
        print(f"\nError: {exc}")


def actualizar_libro(biblioteca: BibliotecaMongo) -> None:
    print("\n--- Actualizar libro ---")
    libro_id = input("Ingrese el ID del libro a actualizar: ").strip()

    try:
        libro = biblioteca.obtener_libro_por_id(libro_id)
        if not libro:
            print("No se encontró un libro con ese ID.")
            return

        print("\nDatos actuales del libro:")
        print(formatear_libro(libro))
        print("\nDeje el campo vacío si no desea cambiarlo.")

        nuevo_titulo = input("Nuevo título: ")
        nuevo_autor = input("Nuevo autor: ")
        nuevo_genero = input("Nuevo género: ")
        nuevo_estado = input("Nuevo estado de lectura (leido / no leido): ")

        actualizado = biblioteca.actualizar_libro(
            libro_id,
            {
                "titulo": nuevo_titulo,
                "autor": nuevo_autor,
                "genero": nuevo_genero,
                "estado_lectura": nuevo_estado,
            },
        )

        if actualizado:
            print("\nLibro actualizado correctamente.")
        else:
            print("\nNo hubo cambios aplicados. Verifique si escribió datos nuevos.")
    except Exception as exc:
        print(f"\nError: {exc}")


def eliminar_libro(biblioteca: BibliotecaMongo) -> None:
    print("\n--- Eliminar libro ---")
    libro_id = input("Ingrese el ID del libro a eliminar: ").strip()

    try:
        libro = biblioteca.obtener_libro_por_id(libro_id)
        if not libro:
            print("No se encontró un libro con ese ID.")
            return

        print("\nLibro encontrado:")
        print(formatear_libro(libro))
        confirmacion = input("¿Está seguro de eliminarlo? (s/n): ").strip().lower()
        if confirmacion != "s":
            print("Operación cancelada.")
            return

        eliminado = biblioteca.eliminar_libro(libro_id)
        if eliminado:
            print("\nLibro eliminado correctamente.")
        else:
            print("\nNo se pudo eliminar el libro.")
    except Exception as exc:
        print(f"\nError: {exc}")


def main() -> None:
    biblioteca = BibliotecaMongo()

    try:
        biblioteca.conectar()
        print("Conexión a MongoDB establecida correctamente.")
    except Exception as exc:
        print(f"No fue posible iniciar la aplicación: {exc}")
        return

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            agregar_libro(biblioteca)
            pausar()
        elif opcion == "2":
            actualizar_libro(biblioteca)
            pausar()
        elif opcion == "3":
            eliminar_libro(biblioteca)
            pausar()
        elif opcion == "4":
            listar_libros(biblioteca)
            pausar()
        elif opcion == "5":
            buscar_libros(biblioteca)
            pausar()
        elif opcion == "6":
            biblioteca.cerrar()
            print("\nPrograma finalizado correctamente.")
            break
        else:
            print("\nOpción no válida. Intente nuevamente.")
            pausar()


if __name__ == "__main__":
    main()
