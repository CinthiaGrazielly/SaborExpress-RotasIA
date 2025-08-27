# Roteiro de Vídeo Pitch (até 4 minutos) - Sabor Express

**Duração total sugerida:** 3:30 - 4:00 minutos

---
## 0:00 - 0:20 | Abertura (20s)
- "Olá, eu sou [SEU NOME] e este é o projeto 'Sabor Express - Otimização Inteligente de Rotas'."
- "Objetivo: reduzir atrasos e custos das entregas usando IA."

## 0:20 - 1:00 | Problema (40s)
- "A Sabor Express enfrenta rotas manuais que causam atrasos, mais gasto com combustível e clientes insatisfeitos."
- "Nossa meta: rotas mais rápidas, agrupamento de entregas e redução de quilometragem."

## 1:00 - 1:50 | Solução técnica (50s)
- "Modelamos a cidade como um grafo (nós = locais, arestas = ruas com peso = distância)."
- "Usamos BFS/DFS como comparação, e A* para encontrar rotas otimizadas com heurística."
- "Para agrupar entregas próximas usamos K-Means, formando zonas para cada entregador."

## 1:50 - 2:40 | Demonstração (50s)
- Mostre a tela com o repositório no GitHub (README + src).
- Execute no terminal: `python src/main.py`
- "Aqui vemos o resultado: caminhos calculados e as imagens geradas (grafo e clusters)."

## 2:40 - 3:10 | Resultados e métricas (30s)
- "Comparando: BFS/DFS retornam caminhos válidos mas menos eficientes; A* reduz a distância total."
- "Exemplo prático: antes 15 km → depois 10 km (simulação com dados de exemplo)."

## 3:10 - 3:40 | Conclusão (30s)
- "Este projeto demonstra como técnicas clássicas de IA podem melhorar operações do delivery."
- "Melhorias futuras: integrar dados de trânsito em tempo real e otimização multi-entregador."

## 3:40 - 4:00 | Encerramento (20s)
- "Obrigado — link do repositório e instruções estão no README."
- "Perguntas? Meu contato: [seu email]."
