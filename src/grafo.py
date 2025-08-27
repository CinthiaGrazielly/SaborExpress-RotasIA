import networkx as nx
import math

def criar_grafo():
    # Nós com posições (x, y)
    pos = {
        'A': (1,1), 'B': (2,1), 'C': (3,1),
        'D': (1,2), 'E': (2,2), 'F': (3,2),
        'G': (1,3), 'H': (2,3), 'I': (3,3)
    }
    G = nx.Graph()
    for node, p in pos.items():
        G.add_node(node, pos=p)

    # ligar nós adjacentes (grade 3x3)
    edges = [
        ('A','B'),('B','C'),
        ('D','E'),('E','F'),
        ('G','H'),('H','I'),
        ('A','D'),('D','G'),
        ('B','E'),('E','H'),
        ('C','F'),('F','I'),
        # algumas conexões diagonais opcionais
        ('A','E'),('C','E'),('G','E'),('I','E')
    ]
    for u,v in edges:
        (x1,y1) = pos[u]
        (x2,y2) = pos[v]
        dist = math.hypot(x2-x1, y2-y1)
        G.add_edge(u, v, weight=round(dist,3))
    return G
