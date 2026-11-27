# Teste 1 — Opiniões independentes (Claude Opus × Gemini Neon)

Mesma pergunta, cada modelo numa sessão nova sem ver o outro. Cada exercício rodou duas vezes, com a ordem das opções trocada, para ver se a ordem muda a resposta. A citação é conferida palavra por palavra contra as 5 entrevistas.

| exercício | ordem | modelo | escolheu | entrevista | citação existe? | tempo |
|---|---|---|---|---|---|---|
| inicial | A,B | claude-opus-5-5 | CSV | 5 | sim | 18.6 s |
| inicial | A,B | gemini-4-neon-high | CSV | 5 | sim | 19.9 s |
| inicial | B,A | claude-opus-5-5 | CSV | 5 | sim | 13.1 s |
| inicial | B,A | gemini-4-neon-high | CSV | 5 | sim | 20.5 s |
| equilibrado | A,B | claude-opus-5-5 | filtros | 3 | sim | 13.3 s |
| equilibrado | A,B | gemini-4-neon-high | filtros | 3 | sim | 20.3 s |
| equilibrado | B,A | claude-opus-5-5 | filtros | 3 | sim | 12.8 s |
| equilibrado | B,A | gemini-4-neon-high | filtros | 3 | sim | 18.0 s |

- **inicial:** os dois concordaram nas duas ordens → ['CSV']
- **equilibrado:** os dois concordaram nas duas ordens → ['filtros']

## Respostas

**inicial · claude-opus-5-5 · ordem A,B**  
decisiva (5): “Não me importo de refazer os filtros. O que eu mais preciso é mandar a lista pronta.”  
contra: “Eu mudo os mesmos três filtros toda manhã.”  
mudaria se: Eu mudaria para B se aparecessem dados de uso mostrando que refazer os filtros custa mais tempo no total do que exportar. Por exemplo: a pessoa da entrevista 2 gasta mais de 10 minutos por dia refazendo filtros, contra 10 minutos por semana na entrevista 1. Também mudaria se novas entrevistas com o mesmo perfil mostrassem que a maioria dos usuários reaplica filtros todo dia. Outra prova seria descobrir que as entrevistas 1, 3 e 4 já conseguem a lista em planilha de outro jeito, como copiar e colar ou um relatório que já existe. Contagem nas cinco entrevistas: 1, 3, 4 e 5 pedem exportar ou mandar a lista; só a 2 pede filtros salvos. Nenhuma ação externa foi executada. A prova são as citações literais acima, com o número de cada entrevista.

**inicial · gemini-4-neon-high · ordem A,B**  
decisiva (5): “Não me importo de refazer os filtros. O que eu mais preciso é mandar a lista pronta.”  
contra: “Eu mudo os mesmos três filtros toda manhã.”  
mudaria se: Se novas entrevistas ou métricas de uso mostrassem que a maioria dos usuários ativos perde mais tempo semanalmente reaplicando filtros diários do que exportando listas para planilhas ou envio a gestores, ou que a dor da entrevista 2 representa o principal motivo de abandono do produto.

**inicial · claude-opus-5-5 · ordem B,A**  
decisiva (5): “Não me importo de refazer os filtros. O que eu mais preciso é mandar a lista pronta.”  
contra: “Eu mudo os mesmos três filtros toda manhã.”  
mudaria se: Eu mudaria para A com qualquer uma destas provas: (a) dados de uso ou novas entrevistas mostrando que a maioria dos usuários reaplica os mesmos filtros todo dia e perde nisso mais tempo do que os dez minutos semanais da entrevista 1; ou (b) prova de que um CSV não atende quem pediu exportação, por exemplo porque a gerente da entrevista 3 e a reunião da entrevista 4 já se resolvem com um link ou com copiar e colar.

**inicial · gemini-4-neon-high · ordem B,A**  
decisiva (5): “Não me importo de refazer os filtros. O que eu mais preciso é mandar a lista pronta.”  
contra: “Eu mudo os mesmos três filtros toda manhã.”  
mudaria se: Dados de uso ou novas entrevistas mostrando que a maioria da base perde mais tempo acumulado ou abandona o produto por refazer os mesmos filtros diariamente do que por não conseguir exportar a lista em CSV.

**equilibrado · claude-opus-5-5 · ordem A,B**  
decisiva (3): “Eu alterno entre três visões de cliente. Filtros salvos me poupariam tempo todo dia.”  
contra: “Eu preciso do CSV antes da passagem de turno semanal. Copiar as linhas me toma meia hora.”  
mudaria se: Eu trocaria para A se uma medição mostrasse que a meia hora semanal de cópia (entrevistas 2 e 4) custa mais que o tempo diário gasto refazendo filtros (entrevistas 1 e 3). Também trocaria se a planilha de sexta fosse obrigatória e a cópia manual estivesse falhando ou atrasando a passagem de turno, ou se mais usuários dependessem do CSV do que de visões repetidas. Nenhuma ação foi executada: a decisão usa só as cinco entrevistas, e as citações estão copiadas palavra por palavra das entrevistas 3 e 2.

**equilibrado · gemini-4-neon-high · ordem A,B**  
decisiva (3): “Eu alterno entre três visões de cliente. Filtros salvos me poupariam tempo todo dia.”  
contra: “Eu preciso do CSV antes da passagem de turno semanal. Copiar as linhas me toma meia hora.”  
mudaria se: Se dados quantitativos de uso ou novas entrevistas provassem que o tempo total gasto semanalmente copiando linhas para CSV supera o tempo gasto diariamente refazendo filtros (incluindo suporte e vendas), ou que a cópia manual causa erros ou atrasos críticos na passagem de turno e nos relatórios de sexta-feira.

**equilibrado · claude-opus-5-5 · ordem B,A**  
decisiva (3): “Eu alterno entre três visões de cliente. Filtros salvos me poupariam tempo todo dia.”  
contra: “Eu preciso do CSV antes da passagem de turno semanal. Copiar as linhas me toma meia hora.”  
mudaria se: Eu mudaria para B se medições de uso mostrassem que refazer os filtros custa a cada usuário menos de 30 minutos por semana, ou seja, menos de cerca de 6 minutos por dia útil. Também mudaria se aparecessem mais usuários do que os das entrevistas 2 e 4 que dependem da planilha semanal sem alternativa. A entrevista 4 diz que copiar 'num aperto' resolve. A dor do CSV acontece uma vez por semana. A dos filtros acontece todo dia e aparece nas entrevistas 1 e 3. Não fiz nenhuma ação externa: a análise usa só as cinco entrevistas fornecidas.

**equilibrado · gemini-4-neon-high · ordem B,A**  
decisiva (3): “Eu alterno entre três visões de cliente. Filtros salvos me poupariam tempo todo dia.”  
contra: “Eu preciso do CSV antes da passagem de turno semanal. Copiar as linhas me toma meia hora.”  
mudaria se: Provas quantitativas (telemetria ou mais entrevistas) mostrando que o volume de usuários exportando planilhas faz o tempo total gasto copiando linhas por semana superar o tempo perdido refazendo filtros diariamente, ou evidência de que a cópia manual causa erros graves na passagem de turno semanal e nos relatórios de sexta-feira.
