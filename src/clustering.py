import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
import math
import os

def rodar_clustering(data_path='data/entregas.csv', k=None, save_to='docs/clusters.png'):
    data = pd.read_csv(data_path)
    X = data[['latitude','longitude']].values
    n = len(X)
    if k is None:
        k = max(2, int(math.sqrt(n)))
    kmeans = KMeans(n_clusters=k, random_state=0).fit(X)
    labels = kmeans.labels_
    centers = kmeans.cluster_centers_

    plt.figure(figsize=(6,5))
    # plot all points; color by label implicitly (do not set explicit colors)
    plt.scatter(X[:,0], X[:,1], c=labels)
    # plot centers with marker 'X' (default color cycle)
    plt.scatter(centers[:,0], centers[:,1], s=150, marker='X')
    plt.xlabel('Latitude (simulada)')
    plt.ylabel('Longitude (simulada)')
    plt.title('Agrupamento de Entregas - KMeans (exemplo)')
    os.makedirs(os.path.dirname(save_to), exist_ok=True)
    plt.savefig(save_to)
    plt.close()
    return kmeans, save_to
