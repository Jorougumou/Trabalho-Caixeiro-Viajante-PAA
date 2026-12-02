import json
import math
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAIO_TERRA_KM = 6371.0


def carregar_pontos(caminho_arquivo):
    """Lê os pontos (longitude, latitude) de um arquivo GeoJSON."""
    with caminho_arquivo.open("r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    pontos = []
    for feature in dados["features"]:
        lon, lat = feature["geometry"]["coordinates"]
        pontos.append((lon, lat))
    return pontos


def distancia_haversine(ponto1, ponto2):
    """Calcula a distância em km entre dois pontos geográficos usando Haversine."""
    lon1, lat1 = math.radians(ponto1[0]), math.radians(ponto1[1])
    lon2, lat2 = math.radians(ponto2[0]), math.radians(ponto2[1])

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    c = 2 * math.asin(math.sqrt(a))
    return RAIO_TERRA_KM * c


def criar_grafo(pontos):
    """Monta a matriz de distâncias (grafo completo) entre todos os pontos."""
    n = len(pontos)
    grafo = [[0.0] * n for _ in range(n)]

    for i in range(n):
        for j in range(i + 1, n):
            dist = distancia_haversine(pontos[i], pontos[j])
            grafo[i][j] = dist
            grafo[j][i] = dist

    return grafo


def held_karp(grafo):
    """
    Resolve o Caixeiro Viajante de forma exata com Programação Dinâmica (Held-Karp).
    Complexidade de tempo: O(n^2 * 2^n)
    Complexidade de espaço: O(n * 2^n)
    """
    n = len(grafo)
    m = n - 1  # quantidade de pontos além do ponto inicial (0)
    total_mascaras = 1 << m  # 2^(n-1) subconjuntos possíveis

    # dp[mascara][u] = menor distância saindo de 0, passando pelos pontos da mascara e parando em (u + 1)
    dp = [[math.inf] * m for _ in range(total_mascaras)]
    pai = [[-1] * m for _ in range(total_mascaras)]

    # Caso base: sair do ponto 0 direto para cada ponto (u + 1)
    for u in range(m):
        dp[1 << u][u] = grafo[0][u + 1]

    # Preenche a tabela para todos os subconjuntos em ordem crescente
    for mascara in range(1, total_mascaras):
        for u in range(m):
            if not (mascara & (1 << u)):
                continue

            mascara_anterior = mascara ^ (1 << u)
            if mascara_anterior == 0:
                continue

            # Testa qual ponto v anterior gera o menor caminho até u
            for v in range(m):
                if mascara_anterior & (1 << v):
                    custo = dp[mascara_anterior][v] + grafo[v + 1][u + 1]
                    if custo < dp[mascara][u]:
                        dp[mascara][u] = custo
                        pai[mascara][u] = v

    # Fecha o ciclo voltando do último ponto até o ponto inicial (0)
    mascara_completa = total_mascaras - 1
    menor_custo = math.inf
    ultimo = -1

    for u in range(m):
        custo_total = dp[mascara_completa][u] + grafo[u + 1][0]
        if custo_total < menor_custo:
            menor_custo = custo_total
            ultimo = u

    # Reconstrói a rota ótima voltando pelos pais
    rota = [0]
    mascara = mascara_completa
    atual = ultimo

    while atual != -1:
        rota.append(atual + 1)
        anterior = pai[mascara][atual]
        mascara ^= (1 << atual)
        atual = anterior

    rota.append(0)
    rota.reverse()

    return menor_custo, rota


def vizinho_mais_proximo(grafo):
    """
    Resolve o Caixeiro Viajante usando o Algoritmo Guloso (Vizinho Mais Próximo).
    Complexidade de tempo: O(n^2)
    Complexidade de espaço: O(n) auxiliar
    """
    n = len(grafo)
    visitado = [False] * n
    visitado[0] = True

    rota = [0]
    atual = 0
    custo_total = 0.0

    for _ in range(n - 1):
        proximo = -1
        menor_dist = math.inf

        for j in range(n):
            if not visitado[j] and grafo[atual][j] < menor_dist:
                menor_dist = grafo[atual][j]
                proximo = j

        visitado[proximo] = True
        rota.append(proximo)
        custo_total += menor_dist
        atual = proximo

    # Volta para o ponto de partida (0)
    custo_total += grafo[atual][0]
    rota.append(0)

    return custo_total, rota


def executar_teste(caminho_arquivo):
    pontos = carregar_pontos(caminho_arquivo)
    grafo = criar_grafo(pontos)

    # 1. Programação Dinâmica (Held-Karp)
    inicio = time.perf_counter()
    custo_dp, rota_dp = held_karp(grafo)
    tempo_dp = (time.perf_counter() - inicio) * 1000

    # 2. Algoritmo Guloso (Vizinho Mais Próximo)
    inicio = time.perf_counter()
    custo_guloso, rota_guloso = vizinho_mais_proximo(grafo)
    tempo_guloso = (time.perf_counter() - inicio) * 1000

    diferenca_pct = ((custo_guloso - custo_dp) / custo_dp) * 100

    print(f"Instância: {caminho_arquivo.name} ({len(pontos)} pontos)")
    print(f"  Held-Karp (Ótimo): {custo_dp:.4f} km | Tempo: {tempo_dp:.2f} ms | Rota: {rota_dp}")
    print(f"  Guloso:            {custo_guloso:.4f} km | Tempo: {tempo_guloso:.4f} ms | Rota: {rota_guloso}")
    print(f"  Diferença do Guloso para o Ótimo: +{diferenca_pct:.2f}%\n")


if __name__ == "__main__":
    instancias = [
        BASE_DIR / "arquivo_dados.json",
        BASE_DIR / "instancias" / "instancia_10_pontos.json",
        BASE_DIR / "instancias" / "instancia_14_pontos.json",
        BASE_DIR / "instancias" / "instancia_16_pontos.json",
    ]

    for arquivo in instancias:
        executar_teste(arquivo)
