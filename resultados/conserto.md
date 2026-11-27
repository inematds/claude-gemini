# Teste 3 — Laço de conserto (Neon acha → Opus corrige → Neon confere)

Página de pedido com defeitos plantados (texto escuro no fundo escuro, cinza claro no branco). Além do Neon olhando o print, uma régua objetiva mede o contraste WCAG de cada texto (mínimo 4,5:1).

| volta | Neon achou | régua acusou | Opus corrigiu? |
|---|---|---|---|
| 1 | 2: light: Cupom BEMVINDO aplicado: R$ 20,00 de desconto; dark: R$ 224,80 | 2 | sim, 47.5 s |
| 2 | 0:  | 0 | — |

**Depois do laço:** régua acusa 0 texto(s) abaixo de 4,5:1 → TUDO LEGÍVEL

Prints finais: `resultados/obra-pedido/print-light.png` e `print-dark.png`.