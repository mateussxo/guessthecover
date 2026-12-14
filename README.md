# Guess the Cover

Mini-jogo web em Python + Flask. Projeto final do CS50P.

#### Rodando em: https://guessthecover-livid.vercel.app/

🎮 Como funciona

O jogo sorteia um álbum e mostra a capa muito pixelada. O jogador digita o nome do álbum (com sugestões enquanto digita) ou clica em Pular. Cada erro ou pulo revela uma versão menos pixelada, em 5 níveis: 8, 16, 32 e 64 pixels por lado, e por fim a capa limpa.

Acertou: confete, com nome do álbum e artista na tela.
Acabaram as chances: o jogo revela a resposta, sem confete.
Jogar novamente sorteia outro álbum sem recarregar a página.
▶️ Como executar
bash
pip install -r requirements.txt
python project.py

Abra http://127.0.0.1:5000/jogo no navegador. Para rodar os testes: pytest -v.

Requisitos: Python 3 e as bibliotecas do requirements.txt (Flask, Pillow, requests, pytest). É preciso internet: as capas vêm dos servidores da Apple e o confete vem de uma CDN.

📁 Arquivos
Arquivo	Descrição
project.py	Servidor Flask: rotas, sorteio, pixelização e checagem do palpite
test_project.py	Testes com pytest
coletor.py	Monta o banco de álbuns consultando a API do iTunes
names.txt	Os 151 artistas usados na coleta
albuns.json	Banco gerado: 751 registros, 726 álbuns únicos
templates/game.html	Página do jogo
static/script_api.js	Lógica do jogo no navegador
🧩 Principais funções e rotas

Funções (project.py): limpar_nome (remove "(Deluxe)", "[Remastered]", "- Single"), normalizar (minúsculas, sem acentos), achar_album (busca por id), baixar_capa (baixa e guarda em cache), gerar_png (gera a capa pixelada por nível, com cache). As três primeiras são testadas.

Rotas: /jogo (página), /jogo/api (sorteia o álbum e guarda o id na sessão), /jogo/api/cover/<id>?nivel=N (capa pixelada), /jogo/nomes (títulos para sugestões), /jogo/chute (confere o palpite, POST) e /jogo/complete (nome e artista do álbum).

---
