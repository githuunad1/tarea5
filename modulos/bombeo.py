"""Simulación del control de nivel de la Tarea 2."""

import math


def evaluar_nivel(nivel):
    """Devuelve el estado textual y el siguiente nivel simulado."""
    if not math.isfinite(nivel) or not 0 < nivel < 100:
        return "ERROR: Falla de lectura del sensor", nivel
    if nivel < 15:
        return "Control: Bomba encendida - Nivel bajo", nivel + 5
    if 15 <= nivel <= 85:
        return "Control: Operación hidráulica normal", nivel + 2
    return "Control: Bomba apagada - Tanque lleno", nivel - 4


def simular_bombeo(nivel=12, limite_muestreo=15):
    """Limita los muestreos y termina ante una lectura crítica."""
    ciclo_actual = 0
    while ciclo_actual < limite_muestreo:
        print(f"Muestreo {ciclo_actual + 1}: {nivel}%")
        estado, siguiente_nivel = evaluar_nivel(nivel)
        print(estado)
        ciclo_actual += 1
        if estado.startswith("ERROR"):
            break
        nivel = siguiente_nivel
    print("Fin seguro de la simulación")
