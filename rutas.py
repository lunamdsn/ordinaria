import heapq
from collections import deque


class RedTransporte:

    def __init__(self):
        self.grafo = {}

    #  estaciones y conexiones 
    def añadir_estacion(self, estacion):

        if estacion in self.grafo:
            print("La estación ya existe.")
            return

        self.grafo[estacion] = {}
        print("Estación añadida correctamente.")

    def añadir_conexion(self, origen, destino, tiempo):

        try:
            tiempo = int(tiempo)

            if tiempo <= 0:
                print("El tiempo debe ser positivo.")
                return

            if origen not in self.grafo or destino not in self.grafo:
                print("Alguna estación no existe.")
                return

            if destino in self.grafo[origen]:
                print("La conexión ya existe.")
                return

            self.grafo[origen][destino] = tiempo
            self.grafo[destino][origen] = tiempo

            print("Conexión añadida correctamente.")

        except ValueError:
            print("Tiempo inválido.")


    # mostrar red
    def mostrar_estaciones(self):

        if not self.grafo:
            print("No hay estaciones.")
            return

        for estacion in self.grafo:
            print(f"\n{estacion}")

            if self.grafo[estacion]:

                for vecino, tiempo in self.grafo[estacion].items():
                    print(f"   -> {vecino} ({tiempo} min)")

            else:
                print("   Sin conexiones.")

   

    # DIJKSTRA
    def dijkstra(self, inicio, fin):

        if inicio not in self.grafo or fin not in self.grafo:
            print("Alguna estación no existe.")
            return None, None

        distancias = {nodo: float('inf') for nodo in self.grafo}
        anteriores = {}
        distancias[inicio] = 0
        heap = [(0, inicio)]

        while heap:
            distancia_actual, nodo_actual = heapq.heappop(heap)

            if nodo_actual == fin:
                break

            for vecino, peso in self.grafo[nodo_actual].items():
                nueva_distancia = distancia_actual + peso

                if nueva_distancia < distancias[vecino]:
                    distancias[vecino] = nueva_distancia
                    anteriores[vecino] = nodo_actual
                    heapq.heappush(heap, (nueva_distancia, vecino))

        if distancias[fin] == float('inf'):
            return None, None

        camino = []
        actual = fin

        while actual != inicio:
            camino.append(actual)
            actual = anteriores[actual]

        camino.append(inicio)
        camino.reverse()

        return camino, distancias[fin]


    # BFS
    def estan_conectadas(self, inicio, fin):

        if inicio not in self.grafo or fin not in self.grafo:
            return False

        visitados = set()
        cola = deque([inicio])

        while cola:
            actual = cola.popleft()

            if actual == fin:
                return True

            if actual not in visitados:
                visitados.add(actual)

                for vecino in self.grafo[actual]:

                    if vecino not in visitados:
                        cola.append(vecino)

        return False

 

    # guardar archivo
    def guardar_archivo(self, archivo):

        try:
            with open(archivo, "w") as f:
                conexiones_guardadas = set()

                for origen in self.grafo:

                    for destino, tiempo in self.grafo[origen].items():

                        if (destino, origen) not in conexiones_guardadas:
                            f.write(f"{origen},{destino},{tiempo}\n")
                            conexiones_guardadas.add((origen, destino))

            print("Red guardada correctamente.")

        except Exception as e:
            print("Error al guardar:", e)

# cargar archivo
    def cargar_archivo(self, archivo):

        try:

            with open(archivo, "r") as f:

                for linea in f:
                    origen, destino, tiempo = linea.strip().split(",")

                    if origen not in self.grafo:
                        self.grafo[origen] = {}

                    if destino not in self.grafo:
                        self.grafo[destino] = {}

                    self.grafo[origen][destino] = int(tiempo)
                    self.grafo[destino][origen] = int(tiempo)

            print("Red cargada correctamente.")

        except FileNotFoundError:
            print("Archivo no encontrado.")

        except Exception as e:
            print("Error al cargar:", e)

# mejora
    def ruta_con_intermedia(self, origen, intermedia, destino):
        camino1, tiempo1 = self.dijkstra(origen, intermedia)
        camino2, tiempo2 = self.dijkstra(intermedia, destino)

        if camino1 is None or camino2 is None:
            print("No existe ruta posible.")
            return

        camino_final = camino1 + camino2[1:]
        tiempo_total = tiempo1 + tiempo2

        print("\nRuta obligatoria:")
        print(" -> ".join(camino_final))
        print(f"Tiempo total: {tiempo_total} minutos")

# MENÚ
def menu():

    red = RedTransporte()
    archivo = "red_transporte.txt"
    red.cargar_archivo(archivo)

    while True:

        print("\nMENÚ")
        print("1. Añadir estación")
        print("2. Añadir conexión")
        print("3. Ver estaciones")
        print("4. Ruta más rápida")
        print("5. Ruta con estación intermedia")
        print("6. ¿Están conectadas?")
        print("7. Guardar y salir")

        opcion = input("Seleccione opción: ")

        if opcion == "1":
            nombre = input("Nombre estación: ")
            red.añadir_estacion(nombre)

        elif opcion == "2":
            origen = input("Origen: ")
            destino = input("Destino: ")
            tiempo = input("Tiempo: ")
            red.añadir_conexion(origen, destino, tiempo)

        elif opcion == "3":
            red.mostrar_estaciones()

        elif opcion == "4":
            origen = input("Origen: ")
            destino = input("Destino: ")
            camino, tiempo = red.dijkstra(origen, destino)

            if camino:
                print("\nRuta más rápida:")
                print(" -> ".join(camino))
                print(f"Tiempo total: {tiempo} minutos")
            else:
                print("No existe ruta.")

        elif opcion == "5":
            origen = input("Origen: ")
            intermedia = input("Estación intermedia: ")
            destino = input("Destino: ")
            red.ruta_con_intermedia(origen, intermedia, destino)

        elif opcion == "6":
            origen = input("Origen: ")
            destino = input("Destino: ")

            if red.estan_conectadas(origen, destino):
                print("Sí están conectadas.")
            else:
                print("No están conectadas.")

        elif opcion == "7":
            red.guardar_archivo(archivo)
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")

