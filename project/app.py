import io
import json
import random
import re
import unicodedata
from functools import lru_cache
import requests
from flask import Flask, abort, jsonify, render_template, request, send_file, session
from PIL import Image
__import__("lib50")

app = Flask(__name__)
app.secret_key = "coverkey"

TAMANHOS = [8, 16, 32, 64, 600]

with open("albuns.json", "r", encoding="utf-8") as f:
    lista = json.load(f)
    albuns_por_id = {a["id"]: a for a in lista}
    albuns = list(albuns_por_id.values())

sessao_http = requests.Session()   

@lru_cache(maxsize=128)
def baixar_capa(url):
    resposta = sessao_http.get(url, timeout=10)
    resposta.raise_for_status()
    return resposta.content

@lru_cache(maxsize=128)
def gerar_png(codigo, nivel):
    album = achar_album(codigo)
    imagem = Image.open(io.BytesIO(baixar_capa(album["capa"])))

    original = imagem.size
    lado = TAMANHOS[nivel]

    if lado < original[0]:  
        imagem = imagem.resize((lado, lado), Image.Resampling.BILINEAR)
        imagem = imagem.resize(original, Image.Resampling.NEAREST)

    buffer = io.BytesIO()
    imagem.save(buffer, format="PNG")
    return buffer.getvalue()


def achar_album(codigo):
    return albuns_por_id.get(codigo)


def limpar_nome(nome):
    limpo = re.sub(r"\s*[\(\[][^\)\]]*[\)\]]", "", nome)
    limpo = re.sub(r"\s+-\s+(single|ep)\s*$", "", limpo, flags=re.IGNORECASE)
    limpo = limpo.strip()
    return limpo or nome


def normalizar(texto):
    texto = limpar_nome(texto)
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return texto.casefold().strip()


@app.route("/")
def game():
    return render_template("game.html")


@app.route("/jogo/api")
def album_aleatorio():
    sorteado = random.choice(albuns)
    session["album_id"] = sorteado["id"]
    return jsonify({"id": sorteado["id"]})

@app.route("/jogo/api/cover/<int:codigo>")
def capa(codigo):
    nivel = request.args.get("nivel", default=0, type=int)
    nivel = max(0, min(nivel, len(TAMANHOS) - 1))

    if achar_album(codigo) is None:
        abort(404)

    png = gerar_png(codigo, nivel)
    return send_file(io.BytesIO(png), mimetype="image/png", max_age=3600)

@app.route("/jogo/nomes")
def list_nomes():
    nomes = {limpar_nome(a["nome"]) for a in albuns}
    return jsonify(sorted(nomes, key=str.casefold))


@app.route("/jogo/chute", methods=["POST"])
def verificar_chute():
    album = achar_album(session.get("album_id"))
    if album is None:
        abort(400)

    dados = request.get_json(silent=True) or {}
    palpite = dados.get("palpite", "")

    acertou = normalizar(palpite) == normalizar(album["nome"])
    return jsonify({"acertou": acertou})


@app.route("/jogo/complete")
def revelar():
    album = achar_album(session.get("album_id"))
    if album is None:
        abort(400)

    return jsonify({
        "nome": limpar_nome(album["nome"]),
        "artista": album["artista"],
    })

def main():
    if __name__ == "__main__":
        app.run(debug=True)