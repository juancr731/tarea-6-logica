CAPACIDAD_CAJA = 12


def leer_cantidad():
    """Solicita y valida que la cantidad total de articulos no sea negativa."""
    while True:
        try:
            cantidad = int(input("Ingrese la cantidad total de articulos: "))
            if cantidad < 0:
                print("Error: la cantidad de articulos no puede ser negativa.")
            else:
                return cantidad
        except ValueError:
            print("Error: ingrese un numero entero valido.")


def calcular_cajas(cantidad):
    """Calcula cuantas cajas completas de 12 unidades pueden llenarse."""
    return cantidad // CAPACIDAD_CAJA


def calcular_sobrantes(cantidad):
    """Calcula cuantos articulos quedan sin empacar."""
    return cantidad % CAPACIDAD_CAJA


def calcular_faltantes(sobrantes):
    """Calcula cuantos articulos faltan para completar otra caja si hay sobrantes."""
    if sobrantes == 0:
        return 0
    return CAPACIDAD_CAJA - sobrantes


def mostrar_resultado(cajas, sobrantes, faltantes):
    """Muestra los resultados del empaque de forma clara."""
    print("\n--- Resultado del empaque ---")
    print("Cajas completas llenas:", cajas)
    print("Articulos sin empacar (sobrantes):", sobrantes)
    print("Articulos faltantes para completar otra caja:", faltantes)


def main():
    cantidad = leer_cantidad()
    cajas = calcular_cajas(cantidad)
    sobrantes = calcular_sobrantes(cantidad)
    faltantes = calcular_faltantes(sobrantes)
    mostrar_resultado(cajas, sobrantes, faltantes)


if __name__ == "__main__":
    main()
