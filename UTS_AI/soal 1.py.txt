from collections import deque

class BlindSearch:
    def __init__(self, graph):
        self.graph = graph
    
    # Breadth-First Search (BFS)
    def bfs(self, start, goal):
        visited = set()
        queue = deque([(start, [start])])
        visited.add(start)
        
        while queue:
            node, path = queue.popleft()
            
            if node == goal:
                return path
            
            for neighbor in self.graph.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        
        return None
    
    # Depth-First Search (DFS)
    def dfs(self, start, goal):
        visited = set()
        
        def dfs_recursive(node, path):
            if node == goal:
                return path
            
            visited.add(node)
            
            for neighbor in self.graph.get(node, []):
                if neighbor not in visited:
                    result = dfs_recursive(neighbor, path + [neighbor])
                    if result:
                        return result
            
            return None
        
        return dfs_recursive(start, [start])

# Contoh penggunaan:
if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }
    
    searcher = BlindSearch(graph)
    
    print("BFS dari A ke F:", searcher.bfs('A', 'F'))
    print("DFS dari A ke F:", searcher.dfs('A', 'F'))
