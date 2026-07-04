"""
Laboratorio de Aplicaciones II - 6° G
Trabajo Práctico N° 6: Gestión de Álbum de Figuritas 
 MENU DEL SISTEMA
"""

from logica_album import Album, Sobre


def mostrar_menu():
    print("\n===== ÁLBUM MUNDIAL 2026 =====")
    print("1. Abrir sobre")
    print("2. Pegar figuritas del sobre")
    print("3. Ver estado del álbum")
    print("4. Ver cuántas faltan para completar (100%)")
    print("5. Salir")


def main():
    nombre = input("¿Cómo te llamás? ") or "Coleccionista"
    mi_album = Album(nombre)
    sobre_actual = None

    while True:
        mostrar_menu()
        op = input("Opción: ").strip()

        if op == "1":
            sobre_actual = Sobre()
            print("\n¡Abriste un sobre! Contenido:")
            for f in sobre_actual.contenido:
                print(f"  - {f.nombre_jugador} ({f.equipo}) [ID: {f.id}]")

        elif op == "2":
            if sobre_actual:
                for f in sobre_actual.contenido:
                    if mi_album.pegar_figurita(f):
                        print(f"Pegaste a {f.nombre_jugador} ({f.equipo}).")
                    else:
                        print(f"{f.nombre_jugador} ya estaba en el álbum. ¡Repetida!")
                sobre_actual = None
            else:
                print("No tenés sobres abiertos. Abrí uno primero (opción 1).")

        elif op == "3":
            mi_album.mostrar_estado()

        elif op == "4":
            faltan = mi_album.contar_faltantes()
            print(f"\nTe faltan {faltan} figuritas para completar el álbum "
                  f"({mi_album.porcentaje_completado()}% completado).")

        elif op == "5":
            print(f"¡Gracias por jugar, {mi_album.propietario}! Hasta la próxima.")
            break

        else:
            print("Opción inválida. Elegí un número del 1 al 5.")


if __name__ == "__main__":
    main()
