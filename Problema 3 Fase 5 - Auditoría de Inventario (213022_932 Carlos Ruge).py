# Nombre del estudiante: Carlos David Ruge Alfonso
# Grupo: 213022_932
# Programa: FUNDAMENTOS DE PROGRAMACIÓN - (213022B_2201)


# PROBLEMA 3 FASE 5: Auditoría de Inventario

"""
Programa: Auditoría de Inventario

Descripción:
Este programa permite auditar el inventario de una tienda
para determinar qué artículos necesitan ser reabastecidos.

Cada artículo contiene:
- Código
- Nombre
- Stock actual
- Stock mínimo requerido

El programa calcula automáticamente la cantidad
que debe solicitarse para cada artículo.
"""

# =========================
# CONSTANTES
# =========================

# Cantidad mínima de artículos en el inventario
CANTIDAD_ARTICULOS = 5


# =========================
# MATRIZ DE INVENTARIO
# =========================

# Cada fila contiene:
# [Código, Nombre, Stock Actual, Stock Mínimo]

inventario = [
    ["A001", "Cuadernos", 5, 10],
    ["A002", "Lapiceros", 15, 10],
    ["A003", "Borradores", 2, 8],
    ["A004", "Marcadores", 12, 12],
    ["A005", "Reglas", 4, 6]
]


# =========================
# FUNCIONES
# =========================

def calcular_pedido(stock_actual, stock_minimo):
    """
    Calcula la cantidad exacta que debe pedirse.

    Parámetros:
    stock_actual (int): Cantidad actual disponible.
    stock_minimo (int): Cantidad mínima requerida.

    Retorna:
    int: Cantidad que debe solicitarse.
    """

    # Verificar si el stock actual es menor al mínimo
    if stock_actual < stock_minimo:

        # Calcular diferencia faltante
        cantidad_pedir = stock_minimo - stock_actual

    else:
        # No es necesario pedir artículos
        cantidad_pedir = 0

    return cantidad_pedir


# =========================
# PROGRAMA PRINCIPAL
# =========================

print("======================================")
print("      LISTA DE REABASTECIMIENTO")
print("======================================\n")


# Recorrer toda la matriz del inventario
for articulo in inventario:

    # Guardar cada dato de la fila en variables
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamar la función para calcular pedido
    cantidad = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar resultados
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad)

    print("----------------------------------")