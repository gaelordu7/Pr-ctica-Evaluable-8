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