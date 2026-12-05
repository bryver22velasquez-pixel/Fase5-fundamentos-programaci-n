# Problema 3: Reabastecimiento de inventario
# Formato de cada fila: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]

MATRIZ_INVENTARIO = [
    ["A001", "Sensor de presión", 4, 10],     # Requiere reabastecer: 10 - 4 = 6
    ["A002", "Válvula reguladora", 12, 12], # Stock igual al mínimo (límite): 0
    ["A003", "Manómetro digital", 15, 8],   # Stock mayor al mínimo: 0
    ["A004", "Cable de control", 2, 7],     # Requiere reabastecer: 7 - 2 = 5
    ["A005", "Empaque de brida", 0, 6],     # Stock en cero (límite inferior): 6
]


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """Determina la cantidad exacta a pedir según el stock actual y el stock mínimo requerido."""
    if stock_actual < 0 or stock_minimo < 0:
        raise ValueError("El stock actual y el stock mínimo requerido no pueden ser negativos.")

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_reporte_reabastecimiento(matriz: list) -> list:
    """Recorre la matriz de inventario y calcula la cantidad a solicitar por artículo."""
    if len(matriz) < 5:
        raise ValueError("La matriz debe contener al menos 5 artículos.")

    resultados = []
    for fila in matriz:
        codigo, nombre, stock_actual, stock_minimo = fila
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        resultados.append((nombre, cantidad_pedir))
    return resultados


def main() -> None:
    reporte = generar_reporte_reabastecimiento(MATRIZ_INVENTARIO)
    print("LISTA DE REABASTECIMIENTO DE INVENTARIO")
    print("-" * 42)+
    for nombre, cantidad_pedir in reporte:
        print(f"Artículo: {nombre} | Cantidad a pedir: {cantidad_pedir}")


if __name__ == "__main__":
    main()