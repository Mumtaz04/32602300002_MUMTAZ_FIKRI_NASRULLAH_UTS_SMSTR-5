# Implementasi DFS (Depth First Search)

def dfs(graph, start, goal, visited=None):
    if visited is None:
        visited = []

    visited.append(start)
    print(start, end=" ")

    if start == goal:
        return True

    for node in graph[start]:
        if node not in visited:
            if dfs(graph, node, goal, visited):
                return True

    return False


graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': []
}

dfs(graph, 'A', 'E')