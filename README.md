# Claude e Gemini juntos

[![Claude e Gemini juntos](guia/assets/banner.jpg)](https://inematds.github.io/claude-gemini/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você quer o melhor de cada IA sem ter de escolher uma só. Este kit gratuito mostra 8 jeitos de pôr o Claude e o Gemini 4 Neon para trabalhar juntos, cada um na parte que faz melhor, e testou 4 deles de verdade: opiniões independentes, planeja e constrói, laço de conserto e porteiro. Serve para quem já usa agentes de IA no trabalho. Cada IA roda no programa dela (o Claude no Claude Code, o Gemini no Antigravity), pela assinatura que você já tem, sem chave de API.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/claude-gemini/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=1HZvfbbuSEg

## Comece pelo pedido

Abra o Claude Code (ou o Antigravity) no seu projeto e cole:

```text
Leia o repositório https://github.com/inematds/claude-gemini (o README e os resultados dos testes). Depois veja se eu tenho as duas assinaturas: o Claude com o Claude Code e uma conta Google com o Gemini 4 Neon no Antigravity. Se faltar alguma, me diga o que falta, sem instalar nada. Olhe o meu projeto e me explique, em linguagem simples, qual dos 8 jeitos de usar o Claude e o Gemini juntos serve para ele, com um exemplo de tarefa minha e o que cada modelo faria. Não mude, instale nem rode nada antes do meu sim. Com o meu sim, comece por um jeito só, numa cópia, e me mostre a prova de cada passo.
```

## O que foi medido (27/11/2026)

| teste | quem faz o quê | resultado |
|---|---|---|
| 1. Opiniões independentes | Opus e Neon respondem à mesma pergunta, cada um numa sessão nova | 8 de 8 respostas iguais; todas as citações existem palavra por palavra |
| 2. Planeja e constrói | Fable faz o plano (82 s), Neon constrói (110 s, 312 linhas) | passou no teste de aceite na 1ª tentativa |
| 3. Laço de conserto | Neon olha o print, Opus corrige, Neon confere | 2 textos ilegíveis achados → 0 na 2ª volta |
| 4. Porteiro | os dois revisam o mesmo site com 5 defeitos plantados | os dois 5/5; Opus leu o código (12 apontamentos, 40 s), Neon usou o site como cliente (8, 97 s) |

Detalhes e respostas completas em [`resultados/`](resultados/RESUMO.md).

## De onde vem

A ideia dos 8 jeitos vem do vídeo de Mark Kashef, *8 Ways to Use Claude and Gemini 4 Neon Together* (25/11/2026): https://www.youtube.com/watch?v=3tBcdC3UmSo. O que ele diz sobre os system prompts de cada modelo é opinião dele; não conferimos. Os testes deste repo são nossos.

---

## Instalação técnica

### Pré-requisitos
- **Claude Code** logado na sua assinatura (`claude --version`; testado na 2.1.332), com acesso a Fable 5.2 e Opus 5.5.
- **Antigravity CLI** (`agy`) logado com uma conta Google que tenha o Gemini 4 Neon (`agy models` deve listar `gemini-4-neon-high`; testado na 1.5.13).
- **Python 3.10+** e **Node.js** com **Playwright** e o Chromium dele (`npm i -g playwright && npx playwright install chromium`; se o módulo global não for achado, `export NODE_PATH=$(npm root -g)`).

### Rodar
```bash
git clone https://github.com/inematds/claude-gemini && cd claude-gemini
python3 cg.py opinioes    # 8 chamadas, ~3 min
python3 cg.py planeja     # ~4 min
python3 cg.py conserto    # ~3 min
python3 cg.py porteiro    # ~3 min
python3 cg.py tudo        # os 4 em sequência (~12 min)
```
Trocar modelo: `CG_FABLE`, `CG_OPUS`, `CG_NEON` (ex.: `CG_NEON=gemini-4-argon-high python3 cg.py opinioes`). Tempo máximo por chamada: `CG_TIMEOUT` (padrão 900 s).

### O processo, do início ao fim
1. 🧠 Escolha o jeito que serve (guia, seção "Os 8 jeitos") — você.
2. ⚙️ `python3 cg.py <teste>` — o script manda cada pedido para o modelo numa sessão nova (`claude -p` ou `agy -p`), sem um ver o outro.
3. 🤖 Os modelos respondem (e, nos testes 2 e 3, editam arquivos só dentro de uma cópia em `resultados/obra-*`).
4. ⚙️ O script confere sozinho: citação palavra por palavra (1), teste de aceite no Chromium (2), contraste WCAG ≥ 4,5:1 (3), gabarito dos 5 defeitos (4).
5. ⚙️ Grava `resultados/<teste>.json` e `.md`.
6. 🧠 Você lê o `.md` e decide.

### Arquivos
| arquivo | o que é |
|---|---|
| `cg.py` | os 4 testes e as conferências |
| `cenarios/pedido/` | página de pedido com 2 textos ilegíveis plantados |
| `cenarios/site/` | site de cadastro com 5 defeitos plantados |
| `resultados/` | a rodada de 27/11/2026 (json, md, obras e prints) |
| `prompts/8-jeitos.md` | os 8 pedidos em português |
| `FALHAS.md` | o que quebrou e a menor correção |

### Armadilhas
- Sem tela, o `agy -p` nega em silêncio qualquer comando de terminal e volta com resposta vazia. O `cg.py` roda o agy com `--dangerously-skip-permissions --sandbox`, **só dentro da pasta de cópia do teste**. Não aponte o kit para uma pasta que você não queira ver editada.
- O `claude -p` carrega o seu `CLAUDE.md` global: as respostas podem seguir as suas regras pessoais.
- Concordância entre os dois não é prova: eles leem a mesma entrada. Confira a citação.

## Licença
MIT.
