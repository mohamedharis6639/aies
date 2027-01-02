import heapq

def ucs(graph, start, goal):
    queue = [(0, start, [start])]
    visited = set()
    while queue:
        cost, node, path = heapq.heappop(queue)
        if node in visited:
            continue
        visited.add(node)
        if node == goal:
            return path, cost
        for neighbour, weight in graph[node]:
            if neighbour not in visited:
                heapq.heappush(queue, (cost + weight,
                    neighbour, path + [neighbour]))
    return None, float('inf')

graph = {
    'A': [('B', 2), ('C', 5)],
    'B': [('D', 4), ('E', 7)],
    'C': [('F', 3)],
    'D': [('F', 2)],
    'E': [('F', 1)], 'F': []
}
path, cost = ucs(graph, 'A', 'F')
print("Optimal Path:", " -> ".join(path))
print("Minimum Cost:", cost)
