# Autor: Juan Camilo Herrera Ribón
# Grupo: (213022_135)
# Programa: Fundamentos de Programación
# Autoría propia

# Matriz de artículos definidos con id, nombre, stock actual y stock mínimo.
articulos = [[1,"Lata de atún", 10, 20], [2,"Botella de agua", 20, 34],
             [3,"Botella de aceite mediana", 15, 20], [4,"Pan blanco Bimbo", 18, 30], 
             [5,"Bolsa azúcar moreno", 26, 26]]

#Función que verifica el stock actual de todos los articulos y determina si necesitan o no rebaastecimiento.
def stock_necesario():
    
    for articulo in articulos: # Se analizan cada uno de los artículos para ver si tienen el stock mínimo.
        if articulo[2] < articulo[3]: #Si no lo tienen se calcula cuantas unidades necesitan para tenerlo y se imprime.
            cantidad = articulo[3] - articulo[2]
            print(f"El artículo {articulo[0], articulo[1]} necesita reabastecimiento. \n Se necesitan {cantidad} unidades.")
        else: # En caso de tener el stock mínimo se imprime que no necesita un reabastecimiento.
            cantidad = 0
            print(f"El artículo {articulo[0], articulo[1]} no necesita reabastecimiento. \n Se necesitan {cantidad} unidades.")

#Impresión de la lista de articulos.
print("\n===============================") 
print(" |--- Lista de inventario ---|") 
print("===============================")
stock_necesario() # Llamado de la función para realizar las impresiones de cada articulo.