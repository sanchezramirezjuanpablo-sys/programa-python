# Matriz de datos: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    [101, "Producto A", 5, 10],
    [102, "Producto B", 15, 10],
    [103, "Producto C", 8, 12],
    [104, "Producto D", 20, 15],
    [105, "Producto E", 3, 8]
]

# Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar resultados
print("LISTA DE PEDIDOS:")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(f"Artículo: {nombre} | Cantidad a pedir: {cantidad_pedir}")
