from typing import Dict, List, Tuple, Any, Optional

def bellman_ford(grafo: Dict[Any, List[Tuple[Any, float]]], origen: Any) -> Tuple[Optional[Dict[Any, float]], Optional[Dict[Any, Optional[Any]]]]:
    """
    Calcula caminos mínimos y detecta ciclos negativos usando Bellman-Ford.
    
    Returns:
        dist: dict o None si se detecta un ciclo negativo.
        prev: dict o None si se detecta un ciclo negativo.
    """
    # Obtener el conjunto de todos los vértices únicos en el grafo
    vertices = set(grafo.keys())
    for u in grafo:
        for v, _ in grafo[u]:
            vertices.add(v)
            
    dist: Dict[Any, float] = {v: float('inf') for v in vertices}
    prev: Dict[Any, Optional[Any]] = {v: None for v in vertices}
    
    if origen in dist:
        dist[origen] = 0.0

    num_vertices = len(vertices)
    for _ in range(num_vertices - 1):
        for u in grafo:
            if dist[u] == float('inf'):
                continue
            for v, peso in grafo[u]:
                if dist[u] + peso < dist[v]:
                    dist[v] = dist[u] + peso
                    prev[v] = u

    for u in grafo:
        if dist[u] == float('inf'):
            continue
        for v, peso in grafo[u]:
            if dist[u] + peso < dist[v]:
                # Ciclo negativo detectado
                return None, None

    return dist, prev

if __name__ == "__main__":
    print("="*50)
    print(" PRUEBA PROBLEMA 2: ALGORITMO DE BELLMAN-FORD")
    print("="*50)

    grafo_p1 = {
        'A': [('B', 4), ('C', 2), ('E', 1)],
        'B': [('D', 5), ('E', 1)],
        'C': [('D', 6), ('F', 7)],
        'D': [('E', 2), ('F', 8)],
        'E': [], 'F': []
    }
    print("1. Grafo sin pesos negativos (Coincidencia con Dijkstra):")
    d, p = bellman_ford(grafo_p1, 'A')
    print(f"Distancias: {d}\n")

    grafo_negativo = {
        'A': [('B', 1), ('C', 5)],
        'B': [('C', -2)],
        'C': []
    }
    print("2. Grafo con pesos negativos (Sin ciclos anómalos):")
    d_neg, p_neg = bellman_ford(grafo_negativo, 'A')
    print(f"Distancia esperada A->C de -1. Resultado: {d_neg['C']} (Ruta: {d_neg})\n")

    grafo_ciclo_neg = {
        'A': [('B', 1)],
        'B': [('C', -3)],
        'C': [('A', 1)]
    }
    print("3. Grafo con ciclo negativo (A->B->C->A peso total -1):")
    d_ciclo, p_ciclo = bellman_ford(grafo_ciclo_neg, 'A')
    print(f"Resultado (Debe retornar None): Dist= {d_ciclo}, Prev= {p_ciclo}")