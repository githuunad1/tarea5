"""Punto de entrada de la supervisión industrial simulada."""

import math

from modulos.bombeo import simular_bombeo
from modulos.frecuencia import prueba_frecuencia, validar_frecuencia_red
from modulos.registros import consultar_registros


def menu():
    """Centraliza los módulos sin modificar sus umbrales académicos."""
    while True:
        print("\nSUPERVISIÓN INDUSTRIAL SIMULADA")
        print("1. Simular control de bombeo")
        print("2. Consultar registros eléctricos SDM630")
        print("3. Validar frecuencias del inversor solar")
        print("0. Salir")
        try:
            opcion = input("Seleccione una opción: ").strip()
            if opcion == "1":
                entrada = input("Nivel inicial % (Enter = 12): ")
                nivel = float(entrada.replace(",", ".") or "12")
                simular_bombeo(nivel)
            elif opcion == "2":
                consultar_registros()
            elif opcion == "3":
                entrada = input("Frecuencias Hz separadas por ; "
                                "(Enter = prueba de límites): ")
                if not entrada.strip():
                    prueba_frecuencia()
                    continue
                frecuencias = [float(valor.strip().replace(",", "."))
                               for valor in entrada.split(";")]
                if not all(math.isfinite(valor) for valor in frecuencias):
                    raise ValueError("Ingrese frecuencias finitas.")
                validar_frecuencia_red(frecuencias)
                print("Validación finalizada.")
            elif opcion == "0":
                print("Fin del programa.")
                break
            else:
                print("Opción no válida. Intente nuevamente.")
        except ValueError:
            print("Entrada no válida. Utilice valores numéricos finitos.")
        except (EOFError, KeyboardInterrupt):
            print("\nFin del programa.")
            break


if __name__ == "__main__":
    menu()
