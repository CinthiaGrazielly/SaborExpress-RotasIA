import networkx as nx
from collections import deque
import math

def path_length(G, path):
    if not path or len(path) < 2:
        return 0.0
    total = 0.0
    for a,b in zip(path[:-1], path[1:]):
        total += G[a][b].get('weight', 1.0)
    return total

def bfs(G, start, goal):
    visited = set()
    queue = deque([[start]])
    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == goal:
            return path
        if node not in visited:
            for neighbor in G.neighbors(node):
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
            visited.add(node)
    return None

def dfs_recursive(G, start, goal, path=None, visited=None):
    if path is None: path = []
    if visited is None: visited = set()
    path = path + [start]
    visited.add(start)
    if start == goal:
        return path
    for neighbor in G.neighbors(start):
        if neighbor not in visited:
            res = dfs_recursive(G, neighbor, goal, path, visited)
            if res:
                return res
    return None

def a_star(G, start, goal):
    # usa networkx.astar_path com heurística euclidiana baseada nas posições (pos)
    pos = nx.get_node_attributes(G, 'pos')
    def heuristic(u, v):
        (x1,y1) = pos[u]
        (x2,y2) = pos[v]
        return math.hypot(x2-x1, y2-y1)
    try:
        path = nx.astar_path(G, start, goal, heuristic=lambda u,v: heuristic(u,v), weight='weight')
        cost = path_length(G, path)
        return path, cost
    except Exception as e:
        return None, float('inf')
