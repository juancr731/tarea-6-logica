def leer_paquetes():
    """Solicita y valida cinco cantidades de paquetes no negativas."""
    paquetes = []
    for dia in range(1, 6):
        while True:
            try:
                cantidad = int(input(f"Ingrese la cantidad de paquetes del dia {dia}: "))
                if cantidad < 0:
                    print("Error: la cantidad no puede ser negativa.")
                else:
                    paquetes.append(cantidad)
                    break
            except ValueError:
                print("Error: ingrese un numero entero valido.")
    return paquetes


def calcular_total(paquetes):
    """Calcula el total de paquetes procesados."""
    total = 0
    for cantidad in paquetes:
        total += cantidad
    return total


def buscar_mayor(paquetes):
    """Determina la mayor cantidad registrada en los cinco dias."""
    mayor = paquetes[0]
    for cantidad in paquetes[1:]:
        if cantidad > mayor:
            mayor = cantidad
    return mayor


def contar_dias_mayores(paquetes):
    """Cuenta en cuantos dias se procesaron mas de 20 paquetes."""
    dias_mayores = 0
    for cantidad in paquetes:
        if cantidad > 20:
            dias_mayores += 1
    return dias_mayores


def mostrar_resultados(paquetes, total, mayor, cantidad_dias):
    """Muestra el vector y los indicadores calculados."""
    print("\n--- Resultados del registro de paquetes ---")
    print("Paquetes por dia:", paquetes)
    print("Total de paquetes procesados:", total)
    print("Cantidad mayor registrada:", mayor)
    print("Dias con mas de 20 paquetes:", cantidad_dias)


def main():
    paquetes = leer_paquetes()
    total = calcular_total(paquetes)
    mayor = buscar_mayor(paquetes)
    cantidad_dias = contar_dias_mayores(paquetes)
    mostrar_resultados(paquetes, total, mayor, cantidad_dias)


if __name__ == "__main__":
    main()
