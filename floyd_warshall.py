from typing import List, Tuple, Union, Optional

def floyd_warshall(grafo: List[Tuple[int, int, float]], n: int) -> Tuple[Optional[List[List[float]]], Optional[List[List[Optional[int]]]]]:
    """
    Algoritmo de programación dinámica de Floyd-Warshall (All-Pairs Shortest Path).
    
    Args:
        grafo: Lista de aristas [(u, v, peso), ...] con vértices indexados 0..n-1
        n: Número total de vértices
    """
    dist: List[List[float]] = [[float('inf')] * n for _ in range(n)]
    next_node: List[List[Optional[int]]] = [[None] * n for _ in range(n)]
    
    for i in range(n):
        dist[i][i] = 0.0
        
    for u, v, peso in grafo:
        if peso < dist[u][v]:
            dist[u][v] = peso
            next_node[u][v] = v

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] != float('inf') and dist[k][j] != float('inf'):
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
                        next_node[i][j] = next_node[i][k]

    for i in range(n):
        if dist[i][i] < 0:
            return None, None

    return dist, next_node

if __name__ == "__main__":
    print("="*50)
    print(" PRUEBA PROBLEMA 3: ALGORITMO DE FLOYD-WARSHALL")
    print("="*50)

    # Vértices 0, 1, 2, 3
    aristas_k4 = [
        (0, 1, 3), (0, 2, 8), (1, 2, 1), (1, 3, 4), (2, 3, 1), (3, 0, 2)
    ]
    n_k4 = 4
    matriz_dist, matriz_next = floyd_warshall(aristas_k4, n_k4)
    print("1. Matriz de distancias mínimas para K4:")
    for fila in matriz_dist:
        print([round(val, 2) if val != float('inf') else 'inf' for val in fila])

    aristas_ciclo_neg = [
        (0, 1, 1), (1, 2, -3), (2, 0, 1)
    ]
    m_d, m_n = floyd_warshall(aristas_ciclo_neg, 3)
    print(f"\n2. Grafo con ciclo negativo. Retorna: {m_d}")