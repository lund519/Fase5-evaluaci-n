# ==============================================================================
# Fase 5 - Evaluación Final POA | Fundamentos de Programación (213022)
# Estudiante: Lundary Chinchilla | Código:xxxxxxx| Grupo: 213022_404
# Problema 1: Evaluación del nivel de compromiso de sesiones de clientes
# ==============================================================================

# Constantes de los umbrales definidos por la lógica de negocio
UMBRAL_DURACION_ALTO = 180
UMBRAL_CLICS_ALTO = 8
UMBRAL_DURACION_BAJO = 60
UMBRAL_CLICS_BAJO = 3

# Índices de columna de la matriz de sesiones
INDICE_ID = 0
INDICE_DURACION = 1
INDICE_CLICS = 2

# Matriz inicial con 6 sesiones (cumple el mínimo de 5 sesiones)
# Formato por fila: [ID del Cliente, Duración en segundos, Número de clics]
MATRIZ_SESIONES = [
    ["CLI-001", 240, 12],  # Alto (duración > 180 y clics > 8)
    ["CLI-002", 45, 7],    # Bajo (duración < 60)
    ["CLI-003", 150, 2],   # Bajo (clics < 3)
    ["CLI-004", 180, 8],   # Medio (valores exactos en el límite superior)
    ["CLI-005", 210, 5],   # Medio (duración > 180 pero clics <= 8)
    ["CLI-006", 310, 15],  # Alto (duración > 180 y clics > 8)
]


def clasificar_compromiso(duracion, clics):
    """Calcula la clasificación de compromiso de una sesión según duración y clics."""
    if not isinstance(duracion, (int, float)) or isinstance(duracion, bool):
        raise TypeError("La duración de la sesión debe ser un valor numérico.")
    if not isinstance(clics, int) or isinstance(clics, bool):
        raise TypeError("El número de clics debe ser un número entero.")
    if duracion < 0 or clics < 0:
        raise ValueError("La duración y el número de clics no pueden ser negativos.")

    if duracion > UMBRAL_DURACION_ALTO and clics > UMBRAL_CLICS_ALTO:
        return "Alto"
    elif duracion < UMBRAL_DURACION_BAJO or clics < UMBRAL_CLICS_BAJO:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_compromiso(matriz_sesiones):
    """Recorre la matriz de sesiones e imprime el informe de compromiso por cliente."""
    print("=" * 62)
    print("   INFORME DE NIVEL DE COMPROMISO DE SESIONES DE CLIENTES")
    print("=" * 62)
    print(f"{'ID Cliente':<14} | {'Duración (s)':<14} | {'Clics':<8} | {'Compromiso'}")
    print("-" * 62)

    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}

    for fila in matriz_sesiones:
        try:
            id_cliente = fila[INDICE_ID]
            duracion = fila[INDICE_DURACION]
            clics = fila[INDICE_CLICS]

            nivel = clasificar_compromiso(duracion, clics)
            conteo[nivel] += 1

            print(f"{id_cliente:<14} | {duracion:<14} | {clics:<8} | {nivel}")
        except (IndexError, TypeError, ValueError) as error:
            print(f"Error al procesar el registro {fila}: {error}")

    print("-" * 62)
    print(
        f"Resumen -> Alto: {conteo['Alto']} | "
        f"Medio: {conteo['Medio']} | "
        f"Bajo: {conteo['Bajo']}"
    )
    print("=" * 62)


if __name__ == "__main__":
    generar_informe_compromiso(MATRIZ_SESIONES)
