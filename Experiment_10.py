import heapq

def astar(graph, h, start, goal):
    queue = [(h[start], 0, start, [start])]
    best = {start: 0}
    while queue:
        f, g, node, path = heapq.heappop(queue)
        if g != best[node]:
            continue
        if node == goal:
            return path, g
        for neighbour, weight in graph[node]:
            new_g = g + weight
            if new_g < best.get(neighbour, float('inf')):
                best[neighbour] = new_g
                heapq.heappush(queue, (new_g + h[neighbour],
                    new_g, neighbour, path + [neighbour]))
    return None, float('inf')

graph = {
    'A': [('B', 2), ('C', 5)],
    'B': [('D', 4), ('E', 7)],
    'C': [('F', 3)],
    'D': [('F', 2)],
    'E': [('F', 1)], 'F': []
}
h = {'A': 7, 'B': 5, 'C': 3, 'D': 2, 'E': 1, 'F': 0}
path, cost = astar(graph, h, 'A', 'F')
print("Optimal Path:", " -> ".join(path))
print("Total Cost:", cost)
