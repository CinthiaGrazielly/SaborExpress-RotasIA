from grafo import criar_grafo
from busca import bfs, dfs_recursive, a_star, path_length
from clustering import rodar_clustering
import networkx as nx
import matplotlib.pyplot as plt
import os

def salvar_grafo_imagem(G, file='docs/grafo.png'):
    pos = nx.get_node_attributes(G, 'pos')
    plt.figure(figsize=(6,6))
    nx.draw(G, pos, with_labels=True, node_size=600)
    # draw edge labels (weights)
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    os.makedirs(os.path.dirname(file), exist_ok=True)
    plt.title('Mapa (grafo) - Sabor Express (exemplo)')
    plt.savefig(file)
    plt.close()

def main():
    G = criar_grafo()
    print('Nós do grafo:', list(G.nodes()))
    print('\nExecutando buscas de exemplo entre A e I...\n')

    p_bfs = bfs(G, 'A', 'I')
    print('BFS caminho A->I:', p_bfs)
    print('Distância BFS:', path_length(G, p_bfs))

    p_dfs = dfs_recursive(G, 'A', 'I')
    print('\nDFS caminho A->I (primeiro encontrado):', p_dfs)
    print('Distância DFS:', path_length(G, p_dfs))

    p_astar, cost_astar = a_star(G, 'A', 'I')
    print('\nA* caminho A->I:', p_astar)
    print('Distância A* (soma dos pesos):', cost_astar)

    # salvar imagem do grafo
    salvar_grafo_imagem(G, file='docs/grafo.png')
    print('\nImagem do grafo gerada em docs/grafo.png')

    # rodar clustering
    kmeans, path = rodar_clustering(data_path='data/entregas.csv', save_to='docs/clusters.png')
    print('\nClustering executado. Imagem salva em', path)
    print('\nFim do demo.\n')

if __name__ == "__main__":
    main()
