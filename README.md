# 🚀 Sabor Express – Otimização Inteligente de Rotas com IA

## 📌 Descrição do Problema
A empresa **Sabor Express** enfrenta atrasos e custos altos no delivery, pois as rotas são definidas manualmente.  
O objetivo deste projeto é usar **Inteligência Artificial** para otimizar as entregas, tornando-as mais rápidas e eficientes.

---

## 🎯 Objetivos
- Modelar a cidade como um **grafo** (bairros = nós, ruas = arestas).  
- Aplicar algoritmos de **busca em grafos** (BFS, DFS, A*) para encontrar rotas.  
- Usar **K-Means** para agrupar pedidos próximos em zonas.  
- Comparar resultados e sugerir melhorias.

---

## 🧠 Abordagem Adotada
1. Representação do mapa da cidade como um **grafo** usando `networkx`.  
2. Implementação de algoritmos clássicos:
   - **BFS** (Busca em Largura).  
   - **DFS** (Busca em Profundidade).  
   - **A\*** (Busca heurística).  
3. Agrupamento de entregas com **K-Means** (`sklearn`).  
4. Avaliação com métricas:
   - Distância total percorrida.  
   - Tempo de execução do algoritmo.  

---

## ⚙️ Estrutura do Projeto
```
/src
   main.py         # script principal
   grafo.py        # construção do grafo
   busca.py        # algoritmos BFS, DFS, A*
   clustering.py   # K-Means
/data
   entregas.csv    # pontos de entrega
/docs
   grafo.png       # imagem do grafo (gerada)
   clusters.png    # imagem do clustering (gerada)
README.md
requirements.txt
```

---

## ▶️ Como Executar (local)
### 1) Instalar dependências
```bash
pip install -r requirements.txt
```

### 2) Rodar o demo
```bash
python src/main.py
```

O script vai gerar imagens em `/docs` (`grafo.png` e `clusters.png`) e imprimir os caminhos encontrados.

---

## 📚 Fontes de Pesquisa
- UPS ORION – Otimização logística em larga escala.  
- Medium – “Optimizing Logistics: Clustering e MILP”.  
- ResearchGate – “AI-Powered Route Optimization”.  
- Kardinal.ai – Case “Fresh Product Delivery”.

---
