"""
Curso: Fundamentos de Programación (Código: 213022)
Edwin Giovanni Becerra Duitama
Actividad: Fase 5 - Evaluación Final POA
Problema 1: Evaluación del nivel de compromiso de sesiones de clientes.
"""


def registrar_sesiones() -> list:
    """
    Solicita al usuario por consola la cantidad de sesiones (mínimo 5) y los
    datos de cada una para construir la matriz bidimensional.

    Retorna:
        list: Matriz con formato [ID del Cliente, Duración (seg), Número de clics].
    """
    matriz_sesiones = []

    # Validar que se ingresen al menos 5 sesiones según el requisito
    while True:
        try:
            cantidad = int(input("Ingrese la cantidad de sesiones a registrar (mínimo 5): "))
            if cantidad >= 5:
                break
            print("Error: Debe registrar al menos 5 sesiones.")
        except ValueError:
            print("Error: Por favor ingrese un número entero válido.")

    print("\n--- REGISTRO DE DATOS DE SESIONES ---")
    for i in range(cantidad):
        print(f"\nSesión #{i + 1}:")
        while True:
            try:
                id_cliente = int(input("  ID del Cliente: "))
                duracion = int(input("  Duración de la sesión (en segundos): "))
                clics = int(input("  Número de clics: "))

                if duracion < 0 or clics < 0:
                    print("  Error: La duración y los clics no pueden ser negativos.")
                    continue

                # Agregar la fila [ID, Duración, Clics] a la matriz
                matriz_sesiones.append([id_cliente, duracion, clics])
                break
            except ValueError:
                print("  Error: Todos los valores deben ser números enteros. Intente de nuevo.")

    return matriz_sesiones


def clasificar_compromiso(duracion: int, clics: int) -> str:
    """
    Calcula la clasificación de compromiso de una sesión según su duración
    y número de clics.

    Parámetros:
        duracion (int): Duración de la sesión en segundos.
        clics (int): Cantidad de clics realizados durante la sesión.

    Retorna:
        str: Nivel de compromiso ('Alto', 'Bajo' o 'Medio').
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_sesiones(matriz_sesiones: list) -> None:
    """
    Recorre la matriz de sesiones, evalúa cada registro y muestra en consola
    el informe final con el ID del cliente y su nivel de compromiso.

    Parámetros:
        matriz_sesiones (list): Matriz con formato [ID, Duración, Clics].
    """
    print("\n" + "=" * 48)
    print(f"{'INFORME DE COMPROMISO DE SESIONES':^48}")
    print("=" * 48)
    print(f"{'ID del Cliente':<20} | {'Nivel de Compromiso':<25}")
    print("-" * 48)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion_seg = sesion[1]
        numero_clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion_seg, numero_clics)
        print(f"{id_cliente:<20} | {clasificacion:<25}")

    print("=" * 48)


def main() -> None:
    """Función principal que coordina el registro y la evaluación."""
    sesiones = registrar_sesiones()
    generar_informe_sesiones(sesiones)


if __name__ == "__main__":
    main()
