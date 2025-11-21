graph = {
    'A': {'B': 2, 'C': 4},
    'B': {'D': 3, 'E': 1},
    'C': {'F': 5},
    'D': {'G': 4},
    'E': {'G': 2},
    'F': {'G': 1},
    'G': {}
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 5,
    'D': 3,
    'E': 2,
    'F': 2,
    'G': 0
}

# implementasi A* Search
import heapq

def astar(graph, start, goal, heuristic):
    pq = [(0 + heuristic[start], 0, start, [start])]

    while pq:
        est_total, cost, node, path = heapq.heappop(pq)

        if node == goal:
            print("Path:", path)
            print("Cost:", cost)
            return path

        for next_node, c in graph[node].items():
            heapq.heappush(
                pq,
                (cost + c + heuristic[next_node], cost + c, next_node, path + [next_node])
            )


astar(graph, 'A', 'G', heuristic)