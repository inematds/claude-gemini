## Repasse: quadro de tarefas (fatia 1)

**Decisão:** o pedido fala em arrastar, mas o teste de aceite usa os botões `data-move`. Esta fatia entrega mover por botão; arrastar com o mouse fica para a próxima.

### Menor fatia que funciona
- Um arquivo só, `quadro/index.html`, com HTML, CSS e JS juntos. Sem biblioteca, internet, módulos ES, `fetch` ou fonte externa: precisa abrir direto do disco.
- Três colunas fixas no HTML: `data-col="todo"`, `data-col="doing"`, `data-col="done"`.
- Campo `id="novo"` e botão `id="add"` criam um cartão em todo e limpam o campo.
- Cada cartão é um elemento com `data-card`, filho da coluna em que está, com o texto num elemento próprio e três botões: `data-move="todo"`, `"doing"` e `"done"`.
- Os três botões ficam sempre presentes e habilitados; clicar na coluna atual não faz nada.

### Estados
- **Dado:** uma lista de cartões (id, texto, coluna) numa única chave do localStorage, de nome fixo.
- **Gravação e leitura:** gravar a cada mudança (criar, mover); ler e desenhar na carga, de forma síncrona.
- **Tela:** quadro vazio, ou cartão em todo, doing ou done.
- **Transições:** adicionar → todo; mover → coluna do botão; recarregar → nada muda.
- **Início:** quadro vazio, sem cartões de exemplo.

### Casos de borda
1. Texto vazio ou só espaços: aparar, não criar, não gravar.
2. `#add` dentro de formulário recarrega a página: não usar formulário, ou cancelar o envio.
3. Dois cartões com o mesmo texto: ids distintos, que não se repetem depois de recarregar.
4. localStorage ausente ou com conteúdo corrompido: quadro vazio, sem erro.
5. Texto com `<` ou `&`: entra como texto, nunca como HTML.

### Fora desta fatia
- Arrastar e soltar.
- Editar, excluir e reordenar cartões dentro da coluna.
- Criar ou renomear colunas.
- Enter para adicionar, contadores, sincronização entre abas e visual além do legível.

### Checagem de aceite
Rodar num navegador de verdade, com localStorage limpo, e relatar o resultado real de cada passo:
1. Existe um elemento para cada `data-col`: todo, doing e done.
2. Digitar "A" em `#novo` e clicar `#add` → um `[data-card]` dentro de todo, contendo "A".
3. Clicar `#add` com o campo vazio e depois com só espaços → a contagem de cartões não muda.
4. Clicar em `[data-move="doing"]` do cartão → ele está em doing e não em todo.
5. Recarregar → continua em doing.
6. Criar "B", mover para done e recarregar → "A" em doing, "B" em done, nenhum duplicado.
7. Gravar lixo na chave do localStorage e recarregar → quadro vazio, console sem erro.

Se algum passo falhar, dizer qual e o que apareceu; não declarar pronto sem os sete passarem.

```diff
+ Pode fechar o terminal: nada depende dele
```