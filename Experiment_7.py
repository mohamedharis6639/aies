# The agent receives only the neighbours of the current location.
environment = {
    'A': ['B', 'C'], 'B': ['A', 'D'],
    'C': ['A', 'E'], 'D': ['B'], 'E': ['C']
}

def observe(location):
    return environment[location]

def search_agent(start, goal):
    visited = set()
    stack = [(start, [start])]
    while stack:
        current, path = stack.pop()
        if current in visited:
            continue
        visited.add(current)
        print("Observing:", current)
        if current == goal:
            return path
        for node in reversed(observe(current)):
            if node not in visited:
                stack.append((node, path + [node]))
    return None

path = search_agent('A', 'E')
print("Goal path:", path)
