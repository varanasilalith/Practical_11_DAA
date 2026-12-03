def floyd_warshall(graph):
    num_vertices = len(graph)
  
    dist = [row[:] for row in graph]

    for k in range(num_vertices):
        
        for i in range(num_vertices):

            for j in range(num_vertices):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist
INF = float('inf')
graph = [
    [0,   3,   INF, 7],
    [8,   0,   2,   INF],
    [5,   INF, 0,   1],
    [2,   INF, INF, 0]
]
shortest_paths = floyd_warshall(graph)
for row in shortest_paths:
    print(row)
