"""
Solución Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Problema 3: Cálculo de reabastecimiento de inventario.
"""


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta a solicitar para un artículo.
    Retorna (stock_minimo - stock_actual) si stock_actual < stock_minimo;
    en caso contrario, retorna 0.
    """
    if stock_actual < 0 or stock_minimo < 0:
        raise ValueError("Las cantidades de stock no pueden ser negativas.")

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_reporte_inventario(inventario: list[list]) -> None:
    """
    Recorre la matriz de inventario y muestra el nombre del artículo
    junto con la cantidad exacta a pedir.
    """
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    for item in inventario:
        _codigo, nombre, stock_actual, stock_minimo = item
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre} | Cantidad a pedir: {cantidad_pedir}")


def main() -> None:
    # Formato de fila: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Teclado mecánico", 4, 10],
        ["ART-02", "Mouse inalámbrico", 15, 12],
        ["ART-03", "Cable HDMI 2.0", 20, 20],
        ["ART-04", "Pasta térmica", 2, 8],
        ["ART-05", "Memoria USB 64GB", 5, 10],
    ]

    generar_reporte_inventario(inventario)


if __name__ == "__main__":
    main()
