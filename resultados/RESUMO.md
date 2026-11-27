# Resumo dos 4 testes reais (27/11/2026, spark-922b, pela assinatura)

Claude pelo `claude -p` (Claude Code 2.1.332): Fable 5.2 e Opus 5.5. Gemini pelo `agy -p` (Antigravity CLI): gemini-4-neon-high, conta Google AI Pro. Nenhuma chave de API.

| teste | o que fizemos | resultado |
|---|---|---|
| 1. Opiniões independentes | mesma pergunta (2 exercícios × 2 ordens) para Opus e Neon, sessões separadas | **8 de 8 respostas concordaram**; todas as citações existem palavra por palavra. Exercício inicial: CSV (entrevista 5). Equilibrado: filtros salvos (entrevista 3). Opus 13–19 s, Neon 18–21 s. |
| 2. Planeja e constrói | Fable escreve o plano (82 s), Neon constrói o quadro de tarefas (110 s, 312 linhas) | **passou no teste de aceite na 1ª tentativa**: bloqueia cartão vazio, cria, move e continua na coluna depois de recarregar |
| 3. Laço de conserto | Neon olha o print claro/escuro em 390 px, Opus corrige o CSS, Neon olha de novo | Neon achou **os 2 textos ilegíveis plantados** (cupom 1,48:1 no claro; total 1,07:1 no escuro); Opus corrigiu em 48 s; **na 2ª volta, 0 ilegíveis** (Neon e régua WCAG concordam) |
| 4. Porteiro | os dois revisam um site com 5 defeitos plantados, só leitura | **os dois pegaram 5/5** e bloquearam a publicação. Opus: 12 apontamentos em 40 s, lendo o código (disse que não abriu no navegador). Neon: 8 apontamentos em 97 s, **subiu o site e percorreu o cadastro como usuário** |

## O que isso mostra
- Concordância não é prova sozinha: os dois leem as mesmas entrevistas. Vale como segurança extra, e a citação conferida é o que pesa.
- O jeito de trabalhar muda: o Claude respondeu mais rápido e achou mais coisa lendo o código; o Neon testou rodando, como usuário. Juntos cobrem os dois lados.
- O plano do Fable foi bom o bastante para o Neon construir certo de primeira.

## Armadilhas (ver FALHAS.md)
- Sem tela, o `agy -p` nega comando de terminal em silêncio (resposta vazia). O kit roda o agy com `--sandbox` e aprovação automática só dentro da pasta de cópia do teste.
- Os testes de 1 a 4 levaram ~12 min no total.
