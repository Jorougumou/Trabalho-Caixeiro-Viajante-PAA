# Trabalho Final de PAA — Problema do Caixeiro Viajante (TSP)

Implementação do **Problema do Caixeiro Viajante (TSP)** aplicado ao roteamento de entregas com coordenadas geográficas reais (GeoJSON), utilizando **Programação Dinâmica (Held-Karp)** como algoritmo principal e **Algoritmo Guloso (Vizinho Mais Próximo)** para comparação.

## Arquivos do projeto

- `algoritmo.py`: leitura dos arquivos GeoJSON, cálculo de distâncias (Haversine), algoritmo de Held-Karp e algoritmo Guloso.
- `arquivo_dados.json`: instância base com 6 pontos reais (Limoeiro do Norte - CE).
- `instancias/`: instâncias maiores (10, 14 e 16 pontos) na mesma região para os experimentos.

## Como executar

Não é necessária nenhuma biblioteca externa, apenas **Python 3**.

```bash
python3 algoritmo.py
```

O programa executa automaticamente as 4 instâncias (6, 10, 14 e 16 pontos) e exibe no terminal a distância total (em km), o tempo de execução (em ms), a rota encontrada por cada algoritmo e a diferença percentual do Guloso em relação ao ótimo.
