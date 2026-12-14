import random
import json
import time 
import requests

def buscar_albuns():
    with open("names.txt", "r", encoding="utf-8") as arquivo:
        lista = [linha.strip() for linha in arquivo if linha.strip()]

    dic = []

    for _ in range(len(lista)):
        escolhido = random.choice(lista)
        lista.remove(escolhido)  

        busca = requests.get(
            "https://itunes.apple.com/search",
            params={"term": escolhido, "media": "music", "entity": "album", "limit": 5},
            timeout=10,
        )

        resultado = busca.json()["results"]
        if not resultado:
            print(f"sem resultado: {escolhido}")
            continue

        for choice in resultado:
            capa = choice["artworkUrl100"].replace("100x100", "600x600")

            album = {
                "nome": choice["collectionName"],
                "artista": choice["artistName"],
                "id": choice["collectionId"],
                "capa": capa,
            }

            dic.append(album)

        time.sleep(3) 

    with open("albuns.json", "w", encoding="utf-8") as f:
        json.dump(dic, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    buscar_albuns()