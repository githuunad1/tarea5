"""Validación iterativa de frecuencia de la Tarea 4."""


def validar_frecuencia_red(frecuencias_nodo, indice=0):
    """Revisa las frecuencias con memoria adicional constante."""
    for posicion in range(indice, len(frecuencias_nodo)):
        frecuencia_actual = frecuencias_nodo[posicion]
        if not 59.5 <= frecuencia_actual <= 60.5:
            print("DESFASE DETECTADO EN EL INVERSOR SOLAR")
    return True


def prueba_frecuencia():
    """Muestra los límites inclusivos y las alertas fuera de rango."""
    for frecuencia in [59.4, 59.5, 60.0, 60.5, 60.6]:
        print(f"Frecuencia evaluada: {frecuencia} Hz")
        validar_frecuencia_red([frecuencia])
        if 59.5 <= frecuencia <= 60.5:
            print("Estado: dentro del rango")
