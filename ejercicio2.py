def leer_espacios():
    """Solicita y valida una matriz de 2x3 con valores unicamente 0 o 1."""
    matriz = []
    filas = 2
    columnas = 3
    for fila in range(filas):
        fila_actual = []
        for col in range(columnas):
            while True:
                try:
                    valor = int(input(f"Ingrese estado [Fila {fila + 1}, Espacio {col + 1}] (0=libre, 1=ocupado): "))
                    if valor in (0, 1):
                        fila_actual.append(valor)
                        break
                    else:
                        print("Error: solo se permiten los valores 0 o 1.")
                except ValueError:
                    print("Error: ingrese un numero entero (0 o 1).")
        matriz.append(fila_actual)
    return matriz


def mostrar_matriz(matriz):
    """Muestra la matriz de 2x3 de forma ordenada."""
    print("\n--- Estado del salon (matriz 2x3) ---")
    for fila in matriz:
        print(" | ".join(str(valor) for valor in fila))


def contar_ocupados(matriz):
    """Cuenta el total de espacios ocupados (valor 1)."""
    ocupados = 0
    for fila in matriz:
        for valor in fila:
            if valor == 1:
                ocupados += 1
    return ocupados


def contar_disponibles(matriz):
    """Cuenta el total de espacios disponibles (valor 0)."""
    disponibles = 0
    for fila in matriz:
        for valor in fila:
            if valor == 0:
                disponibles += 1
    return disponibles


def ocupados_por_fila(matriz):
    """Devuelve una lista con la cantidad de espacios ocupados por cada fila."""
    conteos_fila = []
    for fila in matriz:
        ocupados_fila = 0
        for valor in fila:
            if valor == 1:
                ocupados_fila += 1
        conteos_fila.append(ocupados_fila)
    return conteos_fila


def main():
    matriz = leer_espacios()
    mostrar_matriz(matriz)
    ocupados = contar_ocupados(matriz)
    disponibles = contar_disponibles(matriz)
    por_fila = ocupados_por_fila(matriz)

    print("\nTotal de espacios ocupados:", ocupados)
    print("Total de espacios disponibles:", disponibles)
    for indice, cantidad in enumerate(por_fila, start=1):
        print(f"Espacios ocupados en fila {indice}: {cantidad}")


if __name__ == "__main__":
    main()
