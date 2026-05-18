import time
import random
import matplotlib.pyplot as plt
from dijkstra import dijkstra
from bellman_ford import bellman_ford
from floyd_warshall import floyd_warshall

def generar_grafo_lista_adyacencia(v: int, densidad: float):
    grafo = {i: [] for i in range(v)}
    aristas_posibles = v * (v - 1)
    aristas_totales = int(aristas_posibles * densidad)
    
    creadas = 0
    intentos = 0
    while creadas < aristas_totales and intentos < aristas_totales * 5:
        u = random.randint(0, v - 1)
        w = random.randint(0, v - 1)
        if u != w and not any(vecino == w for vecino, _ in grafo[u]):
            peso = random.uniform(1.0, 20.0)
            grafo[u].append((w, peso))
            creadas += 1
        intentos += 1
    return grafo

def convertir_a_lista_aristas(grafo):
    lista_aristas = []
    for u in grafo:
        for v, peso in grafo[u]:
            lista_aristas.append((u, v, peso))
    return lista_aristas

def ejecutar_experimentos():
    tamanos_pequenos = [10, 20, 50]
    tamanos_medianos = [100, 200, 350] 
    densidad = 0.3  
    
    tiempos_dijkstra = []
    tiempos_bellman = []
    tiempos_floyd = []

    for v in tamanos_pequenos:
        g = generar_grafo_lista_adyacencia(v, densidad)
        aristas = convertir_a_lista_aristas(g)
        
        start = time.perf_counter()
        for nodo in g:
            _ = dijkstra(g, nodo)
        tiempos_dijkstra.append(time.perf_counter() - start)
        
        start = time.perf_counter()
        for nodo in g:
            _, _ = bellman_ford(g, nodo)
        tiempos_bellman.append(time.perf_counter() - start)
        
        start = time.perf_counter()
        _, _ = floyd_warshall(aristas, v)
        tiempos_floyd.append(time.perf_counter() - start)

    print("Experimento completado exitosamente. Generando gráficos estadísticos...")
    
    plt.figure(figsize=(10, 5))
    plt.plot(tamanos_pequenos, tiempos_dijkstra, label='Dijkstra (All-Pairs)', marker='o')
    plt.plot(tamanos_pequenos, tiempos_bellman, label='Bellman-Ford (All-Pairs)', marker='s')
    plt.plot(tamanos_pequenos, tiempos_floyd, label='Floyd-Warshall', marker='^')
    plt.xlabel('Número de Vértices (|V|)')
    plt.ylabel('Tiempo de ejecución (segundos)')
    plt.title('Comparación de Complejidad Empírica (Densidad = 30%)')
    plt.legend()
    plt.grid(True)
    plt.savefig('grafica_rendimiento.png')
    print("Gráfica guardada como 'grafica_rendimiento.png'.")

if __name__ == "__main__":
    ejecutar_experimentos()