# Claude and Gemini together

[![Claude and Gemini together](guia/assets/banner-en.jpg)](https://inematds.github.io/claude-gemini/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

You want the best of each AI without having to pick just one. This free kit shows 8 ways to put Claude and Gemini 4 Neon to work together, each on the part it does best, and it put 4 of them to a real test: independent opinions, plan and build, fix loop, and gatekeeper. It is for people who already use AI agents at work. Each AI runs in its own program (Claude in Claude Code, Gemini in Antigravity), on the subscription you already have, with no API key.

## 📖 User guide

Full guide (landing page + step by step): **https://inematds.github.io/claude-gemini/guia/en/**

🎬 Vídeo: https://www.youtube.com/watch?v=1HZvfbbuSEg

## Start with the prompt

Open Claude Code (or Antigravity) in your project and paste:

```text
Read the repository https://github.com/inematds/claude-gemini (the README and the test results). Then check whether I have both subscriptions: Claude with Claude Code, and a Google account with Gemini 4 Neon in Antigravity. If either one is missing, tell me what is missing, without installing anything. Look at my project and explain to me, in plain language, which of the 8 ways of using Claude and Gemini together suits it, with an example of a task of mine and what each model would do. Do not change, install or run anything before I say yes. Once I say yes, start with just one way, on a copy, and show me the proof of each step.
```

## What was measured (27/11/2026)

| test | who does what | result |
|---|---|---|
| 1. Independent opinions | Opus and Neon answer the same question, each in a new session | 8 of 8 answers matched; every quote exists word for word |
| 2. Plan and build | Fable writes the plan (82 s), Neon builds (110 s, 312 lines) | passed the acceptance test on the 1st attempt |
| 3. Fix loop | Neon looks at the screenshot, Opus fixes, Neon checks | 2 unreadable texts found → 0 on the 2nd round |
| 4. Gatekeeper | both review the same site with 5 planted defects | both 5/5; Opus read the code (12 findings, 40 s), Neon used the site as a customer (8, 97 s) |

Details and full answers in [`resultados/`](resultados/RESUMO.md).

## Where it comes from

The idea of the 8 ways comes from Mark Kashef's video, *8 Ways to Use Claude and Gemini 4 Neon Together* (25/11/2026): https://www.youtube.com/watch?v=3tBcdC3UmSo. What it says about each model's system prompts is the author's opinion; we did not verify it. The tests in this repo are ours.

---

## Technical setup

### Prerequisites
- **Claude Code** logged in to your subscription (`claude --version`; tested on 2.1.332), with access to Fable 5.2 and Opus 5.5.
- **Antigravity CLI** (`agy`) logged in with a Google account that has Gemini 4 Neon (`agy models` should list `gemini-4-neon-high`; tested on 1.5.13).
- **Python 3.10+** and **Node.js** with **Playwright** and its Chromium (`npm i -g playwright && npx playwright install chromium`; if the global module is not found, `export NODE_PATH=$(npm root -g)`).

### Run
```bash
git clone https://github.com/inematds/claude-gemini && cd claude-gemini
python3 cg.py opinioes    # 8 chamadas, ~3 min
python3 cg.py planeja     # ~4 min
python3 cg.py conserto    # ~3 min
python3 cg.py porteiro    # ~3 min
python3 cg.py tudo        # os 4 em sequência (~12 min)
```
Switch models: `CG_FABLE`, `CG_OPUS`, `CG_NEON` (e.g. `CG_NEON=gemini-4-argon-high python3 cg.py opinioes`). Maximum time per call: `CG_TIMEOUT` (default 900 s).

### The process, from start to finish
1. 🧠 Pick the way that fits (guide, section "The 8 ways") — you.
2. ⚙️ `python3 cg.py <teste>` — the script sends each prompt to the model in a new session (`claude -p` or `agy -p`), without either one seeing the other.
3. 🤖 The models answer (and, in tests 2 and 3, edit files only inside a copy in `resultados/obra-*`).
4. ⚙️ The script checks on its own: word-for-word quote (1), acceptance test in Chromium (2), WCAG contrast ≥ 4,5:1 (3), answer key for the 5 defects (4).
5. ⚙️ Writes `resultados/<teste>.json` and `.md`.
6. 🧠 You read the `.md` and decide.

### Files
| file | what it is |
|---|---|
| `cg.py` | the 4 tests and the checks |
| `cenarios/pedido/` | order page with 2 planted unreadable texts |
| `cenarios/site/` | sign-up site with 5 planted defects |
| `resultados/` | the 27/11/2026 run (json, md, builds and screenshots) |
| `prompts/8-jeitos.md` | the 8 prompts in Portuguese |
| `FALHAS.md` | what broke and the smallest fix |

### Pitfalls
- Without a screen, `agy -p` silently denies any terminal command and comes back with an empty answer. `cg.py` runs agy with `--dangerously-skip-permissions --sandbox`, **only inside the test's copy folder**. Do not point the kit at a folder you don't want to see edited.
- `claude -p` loads your global `CLAUDE.md`: the answers may follow your personal rules.
- Agreement between the two is not proof: they read the same input. Check the quote.

## License
MIT.
