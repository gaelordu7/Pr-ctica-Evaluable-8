graph = {
    'a': {'b': 4, 'c': 2, 'e': 1},
    'b': {'a': 4, 'd': 5, 'e': 1},
    'c': {'a': 2, 'd': 6, 'f': 7},
    'd': {'b': 5, 'c': 6, 'e': 2, 'f': 8},
    'e': {'a': 1, 'b': 1, 'd': 2},
    'f': {'c': 7, 'd': 8}
}
class Node:
  def __init__(self, x_coord, y_coord): 
    self.d=float('inf')
    self.parent=None
    self.finished=False
def dijkstra(graph, source)
for node in graph:
  nodes[node]=Node()
node[source].d=0
queue=[(0, source)]
while queue: 
  d,node=heapq.heappop(queue)
  if nodes[node].finished:
    continue
  nodes[node].finished=True
  for neighbor in graph[node]:
    if node[neighbor].finished: 
      continue
    new_d=d+graph[node][neighbor].d:
    if new_d<nodes[neighbor].d:
      nodes[neighbor].d=new_d
      nodes[neighbor].parent=node
      heapq.headppush(queue, (new_d, neighbor))
return nodes
