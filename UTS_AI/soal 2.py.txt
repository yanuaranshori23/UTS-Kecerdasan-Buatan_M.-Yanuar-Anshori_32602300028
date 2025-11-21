import heapq

class AStarSearch:
    def __init__(self, graph, heuristic):
        self.graph = graph
        self.heuristic = heuristic
    
    def a_star(self, start, goal):
        open_set = [(0, start, [start])]
        closed_set = set()
        g_score = {start: 0}
        
        while open_set:
            f_score, node, path = heapq.heappop(open_set)
            
            if node in closed_set:
                continue
            
            if node == goal:
                return path, g_score[node]
            
            closed_set.add(node)
            
            for neighbor, cost in self.graph.get(node, []):
                if neighbor in closed_set:
                    continue
                
                tentative_g = g_score[node] + cost
                
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    g_score[neighbor] = tentative_g
                    f = tentative_g + self.heuristic(neighbor, goal)
                    heapq.heappush(open_set, (f, neighbor, path + [neighbor]))
        
        return None, float('inf')

# Contoh penggunaan dengan heuristic Euclidean
coordinates = {
    'A': (0, 0),
    'B': (1, 2),
    'C': (2, 1),
    'D': (3, 3),
    'E': (2, 4),
    'F': (4, 2)
}

def euclidean_heuristic(node, goal):
    x1, y1 = coordinates.get(node, (0, 0))
    x2, y2 = coordinates.get(goal, (0, 0))
    return ((x2 - x1)**2 + (y2 - y1)**2)**0.5

graph_weighted = {
    'A': [('B', 1), ('C', 4)],
    'B': [('A', 1), ('D', 5), ('E', 2)],
    'C': [('A', 4), ('F', 2)],
    'D': [('B', 5)],
    'E': [('B', 2), ('F', 1)],
    'F': [('C', 2), ('E', 1)]
}

if __name__ == "__main__":
    a_star = AStarSearch(graph_weighted, euclidean_heuristic)
    path, cost = a_star.a_star('A', 'F')
    print("A* Path dari A ke F:", path)
    print("Total Cost:", cost)
