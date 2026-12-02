import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
caminho_arquivo = BASE_DIR / "pontos.geojson"

with caminho_arquivo.open("r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)
    
grafo = []
pontos = dados["features"]

for elemento1 in pontos:
    lista_elemento1 = []

    longitude1 = elemento1["geometry"]["coordinates"][0]
    latitude1 = elemento1["geometry"]["coordinates"][1]

    for elemento2 in pontos:
        longitude2 = elemento2["geometry"]["coordinates"][0]
        latitude2 = elemento2["geometry"]["coordinates"][1]

        if (
            longitude1 == longitude2 and
            latitude1 == latitude2
            ):
            lista_elemento1.append(0)
            continue

        latitudeTotal = abs(longitude1-longitude2)
        altitudeTotal = abs(latitude1-latitude2)

        peso = latitudeTotal + altitudeTotal
        lista_elemento1.append(peso)
    grafo.append(lista_elemento1)                                     



# para servir de explicação e compreendimento 
# a saida da matriz é pra ser algo assim
# OBS: ELA É NÃO DIRECIONADA
# [
#    [0,1,4],
#    [1,0,8],
#    [4,8,0]
#]


