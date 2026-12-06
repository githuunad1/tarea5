"""Mapa académico del analizador Eastron SDM630 de la Tarea 3."""

POWER_SDM = {
    "0x00": {
        "nombre": "Voltaje L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250.0,
        "unidad": "V",
    },
    "0x06": {
        "nombre": "Corriente L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100.0,
        "unidad": "A",
    },
    "0x46": {
        "nombre": "Frecuencia de red",
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52.0,
        "unidad": "Hz",
    },
}


def buscar_registro(entrada):
    """Acepta una dirección hexadecimal o un nombre de variable."""
    clave = entrada.strip().casefold()
    datos = POWER_SDM.get(clave)
    if datos is not None:
        return clave, datos
    for direccion, registro in POWER_SDM.items():
        if registro.get("nombre", "").casefold() == clave:
            return direccion, registro
    return None, None


def consultar_registros():
    """Permite hasta tres intentos de consulta."""
    for direccion, datos in POWER_SDM.items():
        print(f"{direccion}: {datos.get('nombre')}")
    for intento in range(1, 4):
        entrada = input("Dirección o nombre (salir para volver): ")
        if entrada.strip().casefold() == "salir":
            return
        direccion, datos = buscar_registro(entrada)
        if datos is not None:
            print(f"Registro: {direccion} | {datos.get('nombre')}")
            print(f"Fase: {datos.get('phase')}")
            print(f"Formato: {datos.get('data_format')}")
            print(f"Umbral: {datos.get('alarm_threshold')} "
                  f"{datos.get('unidad')}")
            return
        print(f"Registro no encontrado ({intento}/3).")
    print("Fin: máximo de tres intentos.")
