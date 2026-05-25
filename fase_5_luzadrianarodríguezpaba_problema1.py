
# ------------------------------------------------------------
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 1: Clasificación del compromiso de sesiones de clientes

# Nombre del estudiante: Luz Adriana Rodríguez Paba
# Grupo:  213022_74
# Programa: Ingeniería Electrónica
# Código Fuente: Autoría propia
# ------------------------------------------------------------

def clasificar_compromiso(duracion, clics):
    """
    Calcula la clasificación de compromiso de una sesión basándose en duración y clics.
    """
    # Clasificar como "Alto" (si Duración > 180s y Clics > 8)
    if duracion > 180 and clics > 8:
        return "Alto"
    # Clasificar como "Bajo" (si Duración < 60s o Clics < 3)
    elif duracion < 60 or clics < 3:
        return "Bajo"
    # Clasificar como "Medio" en todos los demás casos
    else:
        return "Medio"

def main():
    # Datos Iniciales: Matriz con al menos 5 filas de datos [ID Cliente, Duración, Clics]
    sesiones_clientes = [
        ["CLIENTE-01", 200, 10],  # Cumple >180s y >8 clics -> Alto
        ["CLIENTE-02", 50, 5],    # Cumple <60s -> Bajo
        ["CLIENTE-03", 150, 2],   # Cumple <3 clics -> Bajo
        ["CLIENTE-04", 120, 6],   # No cumple ni Alto ni Bajo -> Medio
        ["CLIENTE-05", 190, 7],   # Duración >180s pero clics no >8 -> Medio
        ["CLIENTE-06", 45, 1]     # Cumple ambas condiciones de Bajo -> Bajo
    ]

    print("=" * 80)
    print("                       INFORME DE NIVEL DE COMPROMISO")
    print("=" * 80)
    print(f"{'ID Cliente':<15} | {'Duración':<15} | {'Clics':<15} | {'Clasificación':<15}")
    print("-" * 80)

    # Iterar sobre la matriz para generar la salida
    for sesion in sesiones_clientes:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        # Llamado al módulo (función)
        nivel = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<15} | {duracion:<15} | {clics:<15} | {nivel:<15}")

    print("-" * 80)
    print("Fin del informe.")

if __name__ == "__main__":
    main()