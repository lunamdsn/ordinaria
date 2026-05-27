# Planificador de rutas en una red de transporte

## Descripción
Este programa modela una red de transporte utilizando un grafo ponderado.  
Permite añadir estaciones y conexiones, calcular rutas óptimas con Dijkstra, comprobar conectividad mediante BFS y guardar/cargar la red desde archivos.

Además, incluye una mejora extra: calcular la ruta más rápida pasando obligatoriamente por una estación intermedia.



# Estructuras de datos utilizadas

## Diccionarios
Se utilizan diccionarios para representar la lista de adyacencia del grafo.
Permiten acceso rápido promedio O(1) a las conexiones de cada estación.

## Sets
Se usan conjuntos para almacenar nodos visitados durante BFS y evitar visitar nodos repetidos.

## Heap / Cola de prioridad
Se utiliza en el algoritmo de Dijkstra para seleccionar eficientemente el nodo con menor distancia acumulada.



# Algoritmos utilizados

## Dijkstra
Se utiliza para calcular la ruta más rápida entre dos estaciones en un grafo ponderado.
Complejidad temporal: O((V + E) log V)
- V = número de vértices
- E = número de aristas

## BFS
Se utiliza para comprobar si dos estaciones están conectadas.
Complejidad temporal: O(V + E)




# Complejidad temporal

## Añadir conexión
Complejidad promedio: O(1)

## Dijkstra
Complejidad temporal: O((V + E) log V)
- V = número de vértices
- E = número de aristas

## Comprobación de conectividad

Complejidad temporal: O(V + E)
- V = número de vértices
- E = número de aristas



# Complejidad espacial
La lista de adyacencia utilizada ocupa: O(V + E)
Siendo más eficiente que una matriz de adyacencia para grafos dispersos.


# Persistencia
La red se guarda en un archivo de texto utilizando lectura y escritura de archivos.


# Validaciones implementadas
- estaciones existentes
- tiempos positivos
- conexiones duplicadas
- control de errores con try/except


# Mejora implementada
Se añadió una funcionalidad extra para calcular la ruta más rápida pasando obligatoriamente por una estación intermedia.

Esta mejora reutiliza el algoritmo de Dijkstra dos veces:
1. origen → intermedia
2. intermedia → destino
Luego combina ambos caminos.

Complejidad: O((V + E) log V)


# Posibles mejoras 
- interfaz gráfica
- mapas interactivos
- persistencia en base de datos
- rutas con múltiples estaciones intermedias
- visualización del grafo