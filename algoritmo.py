import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
caminho_arquivo = BASE_DIR / "pontos.geojson"

with caminho_arquivo.open("r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)
    
grafo = [[],[]]

for elemento1 in dados:
    if (elemento1 + 1) < len(dados):
        if elemen
