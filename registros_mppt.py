"""Módulo de consulta segura de registros del controlador solar Phocos MPPT."""

MAX_INTENTOS_FALLIDOS = 3

REGISTROS_MPPT = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def buscar_registro(direccion_hex):
    """Consulta un registro hexadecimal usando .get() de forma segura."""
    clave = direccion_hex.strip().lower()
    return REGISTROS_MPPT.get(clave)


def ejecutar_consulta():
    """Solicita direcciones hexadecimales con límite de intentos fallidos."""
    intentos = 0
    print("=== CONSULTA DE REGISTROS MPPT PHOCOS ===")

    while intentos < MAX_INTENTOS_FALLIDOS:
        entrada = input("Ingrese dirección (0x10, 0x11, 0x15): ")
        datos = buscar_registro(entrada)
        if datos is not None:
            print(f"[ÉXITO] Registro {entrada.strip()}: {datos}")
            return datos
        intentos += 1
        print(
            f"[ADVERTENCIA] Registro no encontrado. "
            f"Intento {intentos}/{MAX_INTENTOS_FALLIDOS}."
        )

    print("[ERROR] Límite de consultas excedido. Terminal bloqueada.")
    return None


if __name__ == "__main__":
    ejecutar_consulta()
    