# Claude y Gemini juntos

[![Claude y Gemini juntos](guia/assets/banner-es.jpg)](https://inematds.github.io/claude-gemini/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Quieres lo mejor de cada IA sin tener que elegir solo una. Este kit gratuito muestra 8 formas de poner a Claude y a Gemini 4 Neon a trabajar juntos, cada uno en la parte que mejor hace, y probó 4 de ellas de verdad: opiniones independientes, planifica y construye, bucle de corrección y portero. Sirve para quienes ya usan agentes de IA en el trabajo. Cada IA se ejecuta en su propio programa (Claude en Claude Code, Gemini en Antigravity), con la suscripción que ya tienes, sin clave de API.

## 📖 Guía de uso

Guía completa (landing + paso a paso): **https://inematds.github.io/claude-gemini/guia/es/**

🎬 Vídeo: https://www.youtube.com/watch?v=1HZvfbbuSEg

## Empieza por el pedido

Abre Claude Code (o Antigravity) en tu proyecto y pega:

```text
Lee el repositorio https://github.com/inematds/claude-gemini (el README y los resultados de las pruebas). Después verifica si tengo las dos suscripciones: Claude con Claude Code y una cuenta de Google con Gemini 4 Neon en Antigravity. Si falta alguna, dime qué falta, sin instalar nada. Mira mi proyecto y explícame, en lenguaje sencillo, cuál de las 8 formas de usar Claude y Gemini juntos le sirve, con un ejemplo de una tarea mía y lo que haría cada modelo. No cambies, instales ni ejecutes nada antes de que te dé el sí. Con mi sí, empieza por una sola forma, en una copia, y muéstrame la prueba de cada paso.
```

## Lo que se midió (27/11/2026)

| prueba | quién hace qué | resultado |
|---|---|---|
| 1. Opiniones independientes | Opus y Neon responden a la misma pregunta, cada uno en una sesión nueva | 8 de 8 respuestas iguales; todas las citas existen palabra por palabra |
| 2. Planifica y construye | Fable hace el plan (82 s), Neon construye (110 s, 312 líneas) | pasó la prueba de aceptación en el 1.er intento |
| 3. Bucle de corrección | Neon mira la captura, Opus corrige, Neon verifica | 2 textos ilegibles encontrados → 0 en la 2.ª vuelta |
| 4. Portero | los dos revisan el mismo sitio con 5 defectos sembrados | los dos 5/5; Opus leyó el código (12 observaciones, 40 s), Neon usó el sitio como cliente (8, 97 s) |

Detalles y respuestas completas en [`resultados/`](resultados/RESUMO.md).

## De dónde viene

La idea de las 8 formas viene del video de Mark Kashef, *8 Ways to Use Claude and Gemini 4 Neon Together* (25/11/2026): https://www.youtube.com/watch?v=3tBcdC3UmSo. Lo que dice sobre los system prompts de cada modelo es su opinión; no lo verificamos. Las pruebas de este repo son nuestras.

---

## Instalación técnica

### Requisitos previos
- **Claude Code** con la sesión iniciada en tu suscripción (`claude --version`; probado en la 2.1.332), con acceso a Fable 5.2 y Opus 5.5.
- **Antigravity CLI** (`agy`) con la sesión iniciada en una cuenta de Google que tenga Gemini 4 Neon (`agy models` debe listar `gemini-4-neon-high`; probado en la 1.5.13).
- **Python 3.10+** y **Node.js** con **Playwright** y su Chromium (`npm i -g playwright && npx playwright install chromium`; si no se encuentra el módulo global, `export NODE_PATH=$(npm root -g)`).

### Ejecutar
```bash
git clone https://github.com/inematds/claude-gemini && cd claude-gemini
python3 cg.py opinioes    # 8 llamadas, ~3 min
python3 cg.py planeja     # ~4 min
python3 cg.py conserto    # ~3 min
python3 cg.py porteiro    # ~3 min
python3 cg.py tudo        # los 4 en secuencia (~12 min)
```
Cambiar de modelo: `CG_FABLE`, `CG_OPUS`, `CG_NEON` (ej.: `CG_NEON=gemini-4-argon-high python3 cg.py opinioes`). Tiempo máximo por llamada: `CG_TIMEOUT` (por defecto 900 s).

### El proceso, de principio a fin
1. 🧠 Elige la forma que te sirve (guía, sección "Las 8 formas") — tú.
2. ⚙️ `python3 cg.py <teste>` — el script envía cada pedido al modelo en una sesión nueva (`claude -p` o `agy -p`), sin que uno vea al otro.
3. 🤖 Los modelos responden (y, en las pruebas 2 y 3, editan archivos solo dentro de una copia en `resultados/obra-*`).
4. ⚙️ El script verifica solo: cita palabra por palabra (1), prueba de aceptación en Chromium (2), contraste WCAG ≥ 4,5:1 (3), hoja de respuestas de los 5 defectos (4).
5. ⚙️ Guarda `resultados/<teste>.json` y `.md`.
6. 🧠 Lees el `.md` y decides.

### Archivos
| archivo | qué es |
|---|---|
| `cg.py` | las 4 pruebas y las verificaciones |
| `cenarios/pedido/` | página de pedido con 2 textos ilegibles sembrados |
| `cenarios/site/` | sitio de registro con 5 defectos sembrados |
| `resultados/` | la ronda del 27/11/2026 (json, md, obras y capturas) |
| `prompts/8-jeitos.md` | los 8 pedidos en portugués |
| `FALHAS.md` | lo que se rompió y la corrección más pequeña |

### Trampas
- Sin pantalla, `agy -p` deniega en silencio cualquier comando de terminal y vuelve con una respuesta vacía. `cg.py` ejecuta agy con `--dangerously-skip-permissions --sandbox`, **solo dentro de la carpeta de copia de la prueba**. No apuntes el kit a una carpeta que no quieras ver editada.
- `claude -p` carga tu `CLAUDE.md` global: las respuestas pueden seguir tus reglas personales.
- La coincidencia entre los dos no es una prueba: leen la misma entrada. Verifica la cita.

## Licencia
MIT.
