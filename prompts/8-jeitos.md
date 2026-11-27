# Os 8 jeitos de usar o Claude e o Gemini juntos — pedidos em português

Adaptados dos prompts do vídeo de Mark Kashef (25/11/2026). ✅ = testado por nós em 27/11/2026 (`cg.py`). ⬜ = não testado.

Regra de prova (cole no fim de qualquer pedido): *Para cada ação que disser ter feito, devolva uma prova que eu possa conferir (trecho citado, nome de arquivo, saída de teste). Se faltar uma entrada ou ferramenta, marque BLOQUEADO e diga o que falta. Pergunte antes de mudar o combinado.*

## Para decidir
**1. O comitê ⬜** — o Claude lidera e cria várias personas (com o Neon ou com subagentes).
> Use o repositório MiroFish (https://github.com/666ghj/MiroFish) para simular centenas de pessoas que poderiam visitar o nosso site. Crie frases exatas de cada uma e, no fim de todas as simulações, junte e agrupe essas frases.

**2. Opiniões independentes ✅** — mesma pergunta para o Opus e o Neon, cada um numa conversa nova.
> Aqui estão cinco entrevistas de clientes. Só dá para construir uma destas duas funcionalidades neste mês. Escolha uma e cite, palavra por palavra, a frase que decidiu. Cite também a frase mais forte contra a sua escolha e diga que prova mudaria a sua decisão.

## Para construir
**3. Planeja e constrói ✅** — o Fable planeja, o Neon constrói.
> (para o Fable) Planeje a arquitetura deste quadro de arrastar cartões antes de escrever qualquer código. Defina o modelo de dados, como o estado muda e os casos de borda, para o Neon construir sem tropeçar.
> (para o Neon) Use o plano aprovado e construa só a primeira fatia. Confira o projeto antes de supor nomes de arquivo. Devolva os arquivos mudados e o resultado exato das checagens.

**4. Duas partes em paralelo ⬜** — cada um mexe só na sua pasta.
> Construa a tela do nosso cortador de vídeo usando este formato combinado de início e fim. Mexa só na pasta da interface, porque o Sonnet está construindo o exportador de cortes ao mesmo tempo.

## Para consertar
**5. Escolher o modelo pela entrada ⬜** — vídeo para o Neon, texto para o Claude.
> Assista a este vídeo e anote cada mudança visual, corte e mudança de ritmo do primeiro minuto. Depois mande essas notas para o Opus juntar com a transcrição.

**6. Laço de conserto ✅** — o Neon acha, o Opus corrige, o Neon confere (até 3 voltas).
> Capture a página do pedido no modo claro e no escuro, na largura de celular. Aponte todo texto ilegível e, depois que o Opus corrigir, rode exatamente a mesma checagem de novo.

**7. O líder que delega ⬜** — o Neon lidera e passa partes para o Sonnet e o Opus.
> Monte uma maquete 3D do meu novo estúdio usando estas fotos da sala. Passe para o Sonnet as medidas dos móveis e o orçamento. Peça ao Opus a pesquisa (com algo como o Firecrawl) e ajuste a planta.

## Para publicar
**8. O porteiro ✅** — nada vai ao ar sem os dois aprovarem.
> Antes de publicar, revise este projeto procurando link quebrado, arquivo faltando ou problema de segurança. Percorra toda a jornada, começando pelo cadastro, e aponte o que não funciona.
