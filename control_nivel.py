"""Módulo de control de nivel para sistema de bombeo (Escenario 3)."""

NIVEL_MINIMO_ACTIVACION = 15
NIVEL_MAXIMO_APAGADO = 85
INCREMENTO_LLENADO = 5
INCREMENTO_NORMAL = 2
DECREMENTO_VACIADO = 4


def evaluar_nivel(nivel_actual):
    """Evalúa el nivel del tanque (0-100%) y retorna estado, nivel y lazo."""
    if nivel_actual == 0 or nivel_actual == 100:
        return "ERROR: Falla de lectura del sensor", nivel_actual, False
    if nivel_actual < NIVEL_MINIMO_ACTIVACION:
        return (
            "Control: Bomba encendida - Nivel bajo",
            nivel_actual + INCREMENTO_LLENADO,
            True,
        )
    if NIVEL_MINIMO_ACTIVACION <= nivel_actual <= NIVEL_MAXIMO_APAGADO:
        return (
            "Control: Operación hidráulica normal",
            nivel_actual + INCREMENTO_NORMAL,
            True,
        )
    return (
        "Control: Bomba apagada - Tanque lleno",
        nivel_actual - DECREMENTO_VACIADO,
        True,
    )


def ejecutar_control(nivel_inicial=50, ciclos_maximos=10):
    """Ejecuta el ciclo de control de nivel de forma controlada."""
    monitoreo = True
    nivel = nivel_inicial
    ciclo = 0

    while monitoreo and ciclo < ciclos_maximos:
        mensaje, nivel, monitoreo = evaluar_nivel(nivel)
        print(f"Ciclo {ciclo + 1} | Nivel: {nivel}% -> {mensaje}")
        ciclo += 1


if __name__ == "__main__":
    ejecutar_control()
