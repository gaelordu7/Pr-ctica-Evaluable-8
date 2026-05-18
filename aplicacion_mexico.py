import math
from dijkstra import dijkstra
from bellman_ford import bellman_ford

def logistica_mexico():
    print("\n--- CASO 1: LOGÍSTICA DE PAQUETERÍA EN MÉXICO ---")
    rutas_mexico = {
        'CDMX': [('Querétaro', 211), ('Puebla', 130)],
        'Querétaro': [('CDMX', 211), ('Guadalajara', 350), ('León', 125), ('Monterrey', 700)],
        'Puebla': [('CDMX', 130)],
        'León': [('Querétaro', 125), ('Guadalajara', 180)],
        'Guadalajara': [('Querétaro', 350), ('León', 180)],
        'Monterrey': [('Querétaro', 700)]
    }
    
    dist, prev = dijkstra(rutas_mexico, 'CDMX')
    print("Distancias mínimas de distribución desde Hub Central CDMX:")
    for ciudad in dist:
        print(f"  * CDMX -> {ciudad}: {dist[ciudad]} km (Predecesor: {prev[ciudad]})")

def arbitraje_financiero():
    print("\n--- CASO 2: DETECCIÓN DE ARBITRAJE FINANCIERO BANXICO ---")
    monedas = ['MXN', 'USD', 'EUR', 'CAD']
    tasas = {
        'MXN': {'USD': 0.055, 'EUR': 0.051, 'CAD': 0.075},
        'USD': {'MXN': 18.18, 'EUR': 0.92,  'CAD': 1.36},
        'EUR': {'MXN': 19.60, 'USD': 1.09,  'CAD': 1.48},
        'CAD': {'MXN': 13.33, 'USD': 0.74,  'EUR': 0.68}
    }
    
    grafo_arbitraje = {m: [] for m in monedas}
    for m_origen in tasas:
        for m_destino, tasa in tasas[m_origen].items():
            peso_transformado = -math.log(tasa)
            grafo_arbitraje[m_origen].append((m_destino, peso_transformado))
            
    dist, prev = bellman_ford(grafo_arbitraje, 'MXN')
    
    if dist is None:
        print("¡ALERTA! Se ha detectado una oportunidad latente de Arbitraje Financiero.")
        print("Existe un ciclo de conversión donde el producto de las tasas es > 1 (Suma de -log < 0).")
    else:
        print("El mercado cambiario se encuentra estable. No hay ciclos de beneficio inmediato.")

if __name__ == "__main__":
    logistica_mexico()
    arbitraje_financiero()