# Implementasi BFS (Breadth First Search)

from collections import deque

def bfs(graph, start, goal):
    queue = deque([start])
    visited = []

    while queue:
        node = queue.popleft()
        print(node, end=" ")
        visited.append(node)

        if node == goal:
            return True

        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(neighbor)

    return False


graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': []
}

bfs(graph, 'A', 'E')