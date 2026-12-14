# 🎵 Guess the Cover

Mini-jogo web em **Python + Flask**.

🔗 **Jogue agora:** https://guessthecover-livid.vercel.app/

---

## 🎮 Como funciona

O jogo sorteia um álbum e mostra a capa **muito pixelada**. O jogador digita o nome do álbum (com sugestões enquanto digita) ou clica em **Pular**.

Cada erro ou pulo revela uma versão menos pixelada, em 5 níveis:

| Nível | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Pixels por lado | 8 | 16 | 32 | 64 | capa limpa |

**Resultado da rodada:**

- ✅ **Acertou:** confete, com nome do álbum e artista na tela.
- ❌ **Acabaram as chances:** o jogo revela a resposta, sem confete.
- 🔄 **Jogar novamente:** sorteia outro álbum sem recarregar a página.

---

## 📁 Arquivos

| Arquivo | Descrição |
|---|---|
| `project.py` | Servidor Flask: rotas, sorteio, pixelização e checagem do palpite |
| `test_project.py` | Testes com pytest |
| `coletor.py` | Monta o banco de álbuns consultando a API do iTunes |
| `names.txt` | Os 151 artistas usados na coleta |
| `albuns.json` | Banco gerado: 751 registros, 726 álbuns únicos |
| `templates/game.html` | Página do jogo |
| `static/script_api.js` | Lógica do jogo no navegador |

---

## 🧩 Funções (`project.py`)

| Função | O que faz | Testada |
|---|---|---|
| `limpar_nome` | Remove "(Deluxe)", "[Remastered]" e "- Single" do título | ✅ |
| `normalizar` | Deixa em minúsculas e sem acentos | ✅ |
| `achar_album` | Busca o álbum por id | ✅ |
| `baixar_capa` | Baixa a capa e guarda em cache | — |
| `gerar_png` | Gera a capa pixelada por nível, com cache | — |

## 🛣️ Rotas

| Rota | O que faz |
|---|---|
| `/jogo` | Página do jogo |
| `/jogo/api` | Sorteia o álbum e guarda o id na sessão |
| `/jogo/api/cover/<id>?nivel=N` | Capa pixelada no nível pedido |
| `/jogo/nomes` | Títulos para as sugestões |
| `/jogo/chute` | Confere o palpite (POST) |
| `/jogo/complete` | Nome e artista do álbum |
