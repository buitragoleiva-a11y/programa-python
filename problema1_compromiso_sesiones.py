"""
Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
Problema 1: Nivel de compromiso de sesiones de clientes
"""

# Umbrales de la lógica de negocio (constantes)
DURACION_ALTA = 180   # segundos
CLICS_ALTO = 8
DURACION_BAJA = 60    # segundos
CLICS_BAJO = 3


def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Bajo' o 'Medio' según duración y número de clics."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTO:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJO:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    """Recorre la matriz e imprime el ID del cliente y su clasificación."""
    print("=" * 40)
    print("INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<12}{'Compromiso':<12}")
    print("-" * 40)
    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{nivel:<12}")


def main():
    # Matriz: [ID del Cliente, Duración (segundos), Número de clics]
    sesiones = [
        [101, 240, 12],   # Alto
        [102, 45, 10],    # Bajo (duración < 60)
        [103, 200, 2],    # Bajo (clics < 3)
        [104, 120, 5],    # Medio
        [105, 300, 9],    # Alto
        [106, 180, 8],    # Medio (no supera los umbrales de Alto)
    ]
    mostrar_informe(sesiones)


main()
