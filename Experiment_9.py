import heapq

def greedy(graph, h, start, goal):
    queue = [(h[start], start, [start])]
    visited = set()
    while queue:
        _, node, path = heapq.heappop(queue)
        if node in visited:
            continue
        visited.add(node)
        if node == goal:
            return path
        for neighbour in graph[node]:
            if neighbour not in visited:
                heapq.heappush(queue, (h[neighbour],
                    neighbour, path + [neighbour]))
    return None

graph = {
    'A': ['B', 'C'], 'B': ['D'],
    'C': ['E'], 'D': ['F'],
    'E': ['F'], 'F': []
}
h = {'A': 7, 'B': 4, 'C': 2, 'D': 3, 'E': 1, 'F': 0}
path = greedy(graph, h, 'A', 'F')
print("Greedy Path:", " -> ".join(path))
