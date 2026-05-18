import heapq

def dijkstra(grafo, origen):
    dist = {vertice: float('inf') for vertice in grafo}
    prev = {vertice: None for vertice in grafo}
    dist[origen] = 0
    prioridad_cola = [(0, origen)]
    
    while prioridad_cola:
        distancia_actual, u = heapq.heappop(prioridad_cola)

        if distancia_actual > dist[u]:
            continue
            
        for v, peso in grafo[u]:
            nueva_distancia = dist[u] + peso

            if nueva_distancia < dist[v]:
                dist[v] = nueva_distancia
                prev[v] = u
                heapq.heappush(prioridad_cola, (nueva_distancia, v))
                
    return dist, prev
graph = {
    'a': [('b', 4), ('c', 2), ('e', 1)],
    'b': [('d', 5), ('e', 1)],
    'c': [('d', 6), ('f', 7)],
    'd': [('e', 2), ('f', 8)],
    'e': [('d', 2)],
    'f': []  
}

distancias, predecesores = dijkstra(graph, 'a')

print("=== DIJKSTRA ===")
print(f"{'Vértice':<10} | {'Distancia':<10} | {'Predecesor':<10}")
print("-" * 35)
for v in graph:
    d = distancias[v]
    p = str(predecesores[v])
    print(f"{v:<10} | {d:<10} | {p:<10}")

# Dijkstra de 20 vertices y 10 aristas 

import heapq
import random

def dijkstra(grafo, origen):
    dist = {vertice: float('inf') for vertice in grafo}
    prev = {vertice: None for vertice in grafo}
    dist[origen] = 0
    prioridad_cola = [(0, origen)]
    
    while prioridad_cola:
        distancia_actual, u = heapq.heappop(prioridad_cola)
        if distancia_actual > dist[u]:
            continue
            
        for v, peso in grafo[u]:
            nueva_distancia = dist[u] + peso
            if nueva_distancia < dist[v]:
                dist[v] = nueva_distancia
                prev[v] = u
                heapq.heappush(prioridad_cola, (nueva_distancia, v))
                
    return dist, prev

num_vertices = 20
num_aristas = 10

vertices = [str(i) for i in range(num_vertices)]
graph_aleatorio = {v: [] for v in vertices}

aristas_creadas = 0
while aristas_creadas < num_aristas:
    u = random.choice(vertices)
    v = random.choice(vertices)

    if u != v and v not in [vecino for vecino, peso in graph_aleatorio[u]]:
        peso = random.randint(1, 10) 
        graph_aleatorio[u].append((v, peso))
        aristas_creadas += 1

origen = '0' 
distancias, predecesores = dijkstra(graph_aleatorio, origen)

print(f"=== DIJKSTRA - Origen: {origen} ===")
print(f"{'Vértice':<10} | {'Distancia':<10} | {'Predecesor':<10}")
print("-" * 35)
for v in sorted(graph_aleatorio.keys(), key=int):
    d = distancias[v]
    p = str(predecesores[v])
    print(f"{v:<10} | {d:<10} | {p:<10}")
