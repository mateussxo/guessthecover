const cover = document.getElementById("capa");
const botao = document.getElementById("btn");
const campo = document.getElementById("palpite");
const lista = document.getElementById("sugestoes");
const nomeAlbum = document.getElementById("nome");
const nomeArtista = document.getElementById("artista");
const ULTIMO_NIVEL = 4;
let idAtual = null;
let nivel = 0;
let todosNomes = [];

async function carregar_album() {
    const resposta = await fetch("/jogo/api");
    const dados = await resposta.json();
    idAtual = dados.id;
    nivel = 0;
    cover.src = `/jogo/api/cover/${idAtual}?nivel=${nivel}`;
}

async function sugestao() {
    const resposta = await fetch("/jogo/nomes");
    todosNomes = await resposta.json();
}

botao.addEventListener("click", acao_btn);
campo.addEventListener("input", filtrar);
campo.addEventListener("input", atualizar_botao);

function filtrar() {
    const texto = campo.value.toLowerCase();

    if (texto === "") {
        lista.innerHTML = "";
        return;
    }

    const resultados = todosNomes
        .filter(titulo => titulo.toLowerCase().includes(texto))
        .slice(0, 8);

    lista.innerHTML = "";

    for (const titulo of resultados) {
        const item = document.createElement("li");
        item.textContent = titulo;

        item.addEventListener("click", () => {
            campo.value = titulo;
            lista.innerHTML = "";
            atualizar_botao();
        });

        lista.appendChild(item);
    }
}

function atualizar_botao() {
    if (campo.value.trim() === "") {
        botao.textContent = "Skip";
    } else {
        botao.textContent = "Guess";
    }
}

function aumentar_nivel() {
    if (nivel < ULTIMO_NIVEL) {
        nivel++;
        cover.src = `/jogo/api/cover/${idAtual}?nivel=${nivel}`;

        if (nivel === ULTIMO_NIVEL) {
            revelar();
        }
    }
}

function acao_btn() {
    if (campo.value.trim() === "") {
        aumentar_nivel();
    } else {
        enviar_palpite();
    }
}

async function enviar_palpite() {
    const resposta = await fetch("/jogo/chute", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ palpite: campo.value })
    });

    const dados = await resposta.json();

    if (dados.acertou) {
        revelar();
        confete();
    } else {
        campo.value = "";
        atualizar_botao();
        aumentar_nivel();
    }
}

async function revelar() {
    
    cover.src = `/jogo/api/cover/${idAtual}?nivel=${ULTIMO_NIVEL}`;
    
    const resposta = await fetch("/jogo/complete");
    const dados = await resposta.json();

    nomeAlbum.textContent = dados.nome;
    nomeArtista.textContent = dados.artista;
    document.querySelector(".game").classList.add("fim");

    lista.innerHTML = "";
    campo.disabled = true;
    botao.disabled = true;
}

const jogar_again = document.getElementById("novo");
jogar_again.addEventListener("click", nova_rodada);

function nova_rodada() {
    document.querySelector(".game").classList.remove("fim");
    nomeAlbum.textContent = "";
    nomeArtista.textContent = "";
    campo.value = "";
    campo.disabled = false;
    botao.disabled = false;
    atualizar_botao();
    carregar_album();
}

function confete() {
    const count = 200;
    const defaults = {
        origin: { y: 0.7 }
    };

    function fire(particleRatio, opts) {
        confetti({
            ...defaults,
            ...opts,
            particleCount: Math.floor(count * particleRatio)
        });
    }

    fire(0.25, { spread: 26, startVelocity: 55 });
    fire(0.2,  { spread: 60 });
    fire(0.35, { spread: 100, decay: 0.91, scalar: 0.8 });
    fire(0.1,  { spread: 120, startVelocity: 25, decay: 0.92, scalar: 1.2 });
    fire(0.1,  { spread: 120, startVelocity: 45 });
}

carregar_album();
sugestao();