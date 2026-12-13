# Guess the Cover

#### Demo video: <https://www.youtube.com/watch?v=e42PU9WFG6g>

A web mini-game for guessing album covers, built with **Python + Flask**. My CS50P final project.

---

## 🎮 How the game works

1. The game picks a random album and shows its cover **heavily pixelated**.
2. The player types the album name (with suggestions as they type) or clicks **Skip**.
3. Each wrong guess or Skip reveals a **less pixelated** version.
4. There are **5 levels** in total: 8, 16, 32 and 64 pixels per side, and finally the clean cover.
5. Result:
   - **Correct guess:** confetti, with the album name and artist on screen.
   - **Out of chances:** the game reveals the answer, no confetti.
6. The **Play again** button picks another album without reloading the page.

---

## Running the project

```
pip install -r requirements.txt
python project.py
```

Then open `http://127.0.0.1:5000/jogo` in your browser.

To run the tests:

```
pytest -v
```

**Requirements:**

- Python 3 with the libraries in `requirements.txt` (Flask, Pillow, requests and pytest).
- Internet: the covers come from Apple's servers and the confetti comes from a CDN.

---

## 📁 Project files

| File | Description |
|---|---|
| `project.py` | Flask server: routes, album selection, pixelation and guess checking |
| `test_project.py` | `pytest` tests, one for each tested function |
| `coletor.py` | Builds the album database by querying the iTunes API |
| `names.txt` | The 151 artists used for data collection |
| `albuns.json` | Generated database: 751 records, 726 unique albums |
| `templates/game.html` | The game page |
| `static/script_api.js` | In-browser game logic |
| `requirements.txt` | pip dependencies |

---

## 🧩 Main functions (`project.py`)

| Function | What it does | Tested |
|---|---|---|
| `limpar_nome(nome)` | Removes "(Deluxe)", "[Remastered]" and "- Single" from the title | ✅ |
| `normalizar(texto)` | Lowercases the text and strips accents and leading/trailing spaces | ✅ |
| `achar_album(codigo)` | Returns the album by id, or `None` if it doesn't exist | ✅ |
| `baixar_capa(url)` | Downloads the cover once and caches it | — |
| `gerar_png(codigo, nivel)` | Generates the pixelated cover for a level and caches it | — |
| `main()` | Starts the server | — |

**Routes:**

| Route | What it does |
|---|---|
| `/jogo` | The game page |
| `/jogo/api` | Picks an album and stores its id in the session |
| `/jogo/api/cover/<id>?nivel=N` | The pixelated cover at the requested level |
| `/jogo/nomes` | The list of titles for the suggestions |
| `/jogo/chute` | Whether the guess is correct (`POST`) |
| `/jogo/complete` | Name and artist of the round's album |

**`coletor.py`** reads the artists from `names.txt`, fetches up to 5 albums for each one from the public iTunes API, swaps the 100x100 cover for a 600x600 one, and saves everything to `albuns.json`. There is a 3-second pause between searches, so running it in full takes a few minutes. It's only needed if you want to regenerate the database.

---

## 🧠 Design decisions

### 1. Server-side pixelation
Pixelating with CSS would leave the original cover visible in the browser inspector. So **Pillow** shrinks the image and scales it back up with the "nearest neighbor" filter, which produces sharp blocks. The browser only receives the clean cover on the last level.

### 2. The chosen album is kept in the session
The server remembers nothing between two requests. Flask's `session` stores **only the id** in a signed cookie: the player can read it but not modify it. The album name never travels before it should, and the guess is compared on the server.

### 3. Caching for speed
At first, every cover request downloaded and reprocessed the image, and the final cover was slow to appear.

- `lru_cache` stores each cover's download.
- `lru_cache` stores the finished PNG for each album and level.
- A `requests.Session` reuses the connection.

Now only the first load of each album depends on the network.

---

## 🛠️ Technologies used

- **Python 3 and Flask** run the server, define the routes and keep the round's state in the session.
- **Pillow** pixelates the covers on the server, so the browser never receives the original image before the last level.
- **requests** downloads the covers and talks to the public iTunes API. A shared `requests.Session` reuses the connection.
- **pytest** runs the automated tests for the pure functions of the project.
- **JavaScript** (`static/script_api.js`) handles everything that happens in the browser: suggestions, guesses, the Skip button, level changes and the end-of-round screen.
- **A confetti library loaded from a CDN** celebrates a correct guess.

---

## 🔄 What happens during a round

1. The browser opens `/jogo` and receives the game page.
2. The script calls `/jogo/api`. The server picks a random album and stores only its id in the session.
3. The script asks `/jogo/api/cover/<id>?nivel=N` for the pixelated cover at the current level. The server generates the PNG with Pillow, or returns it straight from the cache if it already exists.
4. While the player types, the suggestions come from the list of titles returned by `/jogo/nomes`.
5. When the player submits a guess, the browser sends it with `POST` to `/jogo/chute`. The server normalizes both names and answers whether they match.
6. If the guess is wrong, or the player clicks Skip, the script requests the next, less pixelated level. If the guess is right, or the five levels are over, the script calls `/jogo/complete` to show the album name and artist.

---

## 🧪 Tests

The three functions marked with ✅ in the table above are covered by `test_project.py`: `limpar_nome`, `normalizar` and `achar_album`. They are the functions that do not need the network, so they are easy to test in isolation and the tests run fast. `baixar_capa` and `gerar_png` depend on downloading images, so they were left out of the automated tests and were checked by playing the game. To run everything, use `pytest -v` from the project folder.

---

## 🚀 Possible next steps

- Store the level and the state of the round in the session, to fix the security limitation described below.
- Filter singles and remixes out of the database, or at least mark them, so the albums are fairer to guess.
- Compare the guess against the title **and** the artist, so albums with the same name by different artists stop counting as the same guess.
- Keep a local copy of the covers to let the game work without a connection.

---

## ⚠️ Known limitations

- **Security:** the round's level lives in the browser. Someone using the developer tools can request the clean cover or open `/jogo/complete` before the round ends. The fix would be for the server to store the level and the round's state in the session and only reveal the answer once the round is over. I left this as a next step.
- The database includes **singles and remixes**, which are hard to guess.
- The comparison is **by name**: two albums by different artists with the same title count as the same guess.
- The game **requires internet**.

---