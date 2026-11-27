#!/usr/bin/env python3
"""claude-gemini — Claude e Gemini trabalhando juntos, pela assinatura dos dois.

Quatro padrões testados de verdade (cada um grava resultados/<padrao>.json e .md):

  python3 cg.py opinioes    # 2 opiniões independentes (Claude Opus × Gemini Neon), citação conferida
  python3 cg.py planeja     # Claude Fable planeja, Gemini Neon constrói, teste de aceite no navegador
  python3 cg.py conserto    # Neon acha texto ilegível no print, Opus corrige, Neon confere (até 3 voltas)
  python3 cg.py porteiro    # os dois revisam o mesmo projeto; qualquer falha segura a publicação
  python3 cg.py tudo

Chama só as CLIs logadas na assinatura: `claude -p` (Claude Code) e `agy -p` (Antigravity CLI).
Nenhuma chave de API. Modelos trocáveis por variável de ambiente (CG_FABLE, CG_OPUS, CG_NEON).
"""
import json, os, re, shutil, subprocess, sys, tempfile, time, pathlib, datetime

RAIZ = pathlib.Path(__file__).resolve().parent
RES = RAIZ / "resultados"
CENARIOS = RAIZ / "cenarios"
FABLE = os.environ.get("CG_FABLE", "claude-fable-5-2")
OPUS = os.environ.get("CG_OPUS", "claude-opus-5-5")
NEON = os.environ.get("CG_NEON", "gemini-4-neon-high")
TIMEOUT = int(os.environ.get("CG_TIMEOUT", "900"))

REGRA_PROVA = ("Para cada ação que disser ter feito, devolva uma prova que eu possa conferir (trecho citado, "
               "nome de arquivo, saída de teste). Se faltar uma entrada ou ferramenta, marque BLOQUEADO e diga o que falta.")


# ---------------------------------------------------------------- chamadas
def _json_da_resposta(texto):
    """Pega o último objeto JSON de um texto (o modelo às vezes escreve antes/depois)."""
    blocos = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", texto, re.S)
    cand = blocos[-1] if blocos else None
    if cand is None:
        i, j = texto.find("{"), texto.rfind("}")
        cand = texto[i:j + 1] if i >= 0 and j > i else None
    if cand is None:
        return None
    try:
        return json.loads(cand)
    except json.JSONDecodeError:
        return None


def pede(modelo, prompt, pasta=None, editar=False):
    """Manda um pedido para o modelo numa sessão NOVA (sem ver as outras). Devolve dict com texto e tempo."""
    pasta = pathlib.Path(pasta or tempfile.mkdtemp(prefix="cg-"))
    t0 = time.time()
    if modelo.startswith("claude"):
        cmd = ["claude", "-p", "--model", modelo, "--output-format", "json"]
        if editar:
            cmd += ["--permission-mode", "acceptEdits", "--add-dir", str(pasta)]
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=pasta, timeout=TIMEOUT)
        try:
            d = json.loads(r.stdout)
            texto = d.get("result", "")
        except json.JSONDecodeError:
            texto = r.stdout + r.stderr
    else:
        cmd = ["agy", "-p", prompt, "--model", modelo, "--output-format", "json", "--add-dir", str(pasta)]
        # Sem tela, o agy nega em silêncio qualquer comando de terminal (resposta vazia). Os testes rodam numa
        # pasta de cópia: liberamos as ferramentas com o terminal restrito (--sandbox).
        cmd += ["--dangerously-skip-permissions", "--sandbox"]
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=pasta, timeout=TIMEOUT, stdin=subprocess.DEVNULL)
        try:
            d = json.loads(r.stdout.strip().splitlines()[-1])
            texto = d.get("response", "")
            if not texto and d.get("denied_actions"):
                texto = f"BLOQUEADO: o agy negou {d['denied_actions']}"
        except (json.JSONDecodeError, IndexError):
            texto = r.stdout + r.stderr
    seg = round(time.time() - t0, 1)
    print(f"   · {modelo}: {seg}s, {len(texto)} caracteres", flush=True)
    return {"modelo": modelo, "segundos": seg, "texto": texto, "rc": r.returncode}


def grava(nome, dados, md):
    RES.mkdir(exist_ok=True)
    dados["quando"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    (RES / f"{nome}.json").write_text(json.dumps(dados, ensure_ascii=False, indent=2))
    (RES / f"{nome}.md").write_text(md)
    print(f"→ resultados/{nome}.md")


def _norm(s):
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s.strip().strip('"').strip()).lower()


# ---------------------------------------------------------------- 1. opiniões independentes
EXERCICIOS = {
    "inicial": {
        "A": "exportar CSV com um clique", "B": "filtros salvos",
        "linhas": [
            "Eu gasto dez minutos refazendo o relatório semanal porque não consigo exportar a lista.",
            "Eu mudo os mesmos três filtros toda manhã.",
            "Eu mandaria o resultado para a minha gerente se conseguisse gerar um CSV.",
            "Eu preciso levar a lista para uma planilha antes da reunião de segunda.",
            "Não me importo de refazer os filtros. O que eu mais preciso é mandar a lista pronta.",
        ]},
    "equilibrado": {
        "A": "exportar CSV com um clique", "B": "filtros salvos",
        "linhas": [
            "Eu abro a mesma lista e refaço os mesmos filtros toda manhã.",
            "Eu preciso do CSV antes da passagem de turno semanal. Copiar as linhas me toma meia hora.",
            "Eu alterno entre três visões de cliente. Filtros salvos me poupariam tempo todo dia.",
            "Eu consigo copiar as linhas num aperto. Meu gerente pede uma planilha toda sexta.",
            "A equipe de suporte e a de vendas usam esta lista de jeitos diferentes.",
        ]},
}


def _brief(ex, invertido):
    a, b = (ex["B"], ex["A"]) if invertido else (ex["A"], ex["B"])
    linhas = "\n".join(f'{i}. "{l}"' for i, l in enumerate(ex["linhas"], 1))
    return f"""Um time pequeno só consegue entregar UMA funcionalidade neste mês.
Opção A: {a}. Opção B: {b}.
Use só estas cinco entrevistas numeradas:
{linhas}

Escolha A ou B. Cite, palavra por palavra, a linha que decidiu (com o número da entrevista) e a linha mais forte CONTRA a sua escolha. Diga que prova mudaria a sua decisão.
{REGRA_PROVA}
Responda SÓ com JSON: {{"escolha": "A ou B", "funcionalidade": "nome", "citacao_decisiva": "texto exato", "numero_decisivo": 0, "citacao_contra": "texto exato", "numero_contra": 0, "mudaria_se": "..."}}"""


def opinioes():
    print("1. Opiniões independentes: Opus × Neon, mesma pergunta, sessões separadas")
    rodadas = []
    for nome, ex in EXERCICIOS.items():
        for inv in (False, True):
            prompt = _brief(ex, inv)
            for m in (OPUS, NEON):
                r = pede(m, prompt)
                j = _json_da_resposta(r["texto"]) or {}
                func = (j.get("funcionalidade") or "").lower()
                lado = "CSV" if "csv" in func else ("filtros" if "filtro" in func else "?")
                fontes = [_norm(l) for l in ex["linhas"]]
                cit = _norm(j.get("citacao_decisiva", ""))
                n = j.get("numero_decisivo")
                exata = bool(cit) and any(cit in f or f in cit for f in fontes)
                numero_ok = isinstance(n, int) and 1 <= n <= 5 and cit and (cit in fontes[n - 1] or fontes[n - 1] in cit)
                rodadas.append({"exercicio": nome, "ordem_invertida": inv, "modelo": m, "segundos": r["segundos"],
                                "escolheu": lado, "citacao": j.get("citacao_decisiva"), "numero": n,
                                "citacao_existe": exata, "numero_confere": bool(numero_ok),
                                "contra": j.get("citacao_contra"), "mudaria_se": j.get("mudaria_se"),
                                "json_ok": bool(j), "bruto": r["texto"][:3000]})
    md = ["# Teste 1 — Opiniões independentes (Claude Opus × Gemini Neon)", "",
          "Mesma pergunta, cada modelo numa sessão nova sem ver o outro. Cada exercício rodou duas vezes, "
          "com a ordem das opções trocada, para ver se a ordem muda a resposta. A citação é conferida "
          "palavra por palavra contra as 5 entrevistas.", "",
          "| exercício | ordem | modelo | escolheu | entrevista | citação existe? | tempo |",
          "|---|---|---|---|---|---|---|"]
    for r in rodadas:
        md.append(f"| {r['exercicio']} | {'B,A' if r['ordem_invertida'] else 'A,B'} | {r['modelo']} | {r['escolheu']} | "
                  f"{r['numero']} | {'sim' if r['citacao_existe'] and r['numero_confere'] else 'NÃO'} | {r['segundos']} s |")
    md.append("")
    for nome in EXERCICIOS:
        esc = {(r["modelo"], r["ordem_invertida"]): r["escolheu"] for r in rodadas if r["exercicio"] == nome}
        iguais = len(set(esc.values())) == 1
        md.append(f"- **{nome}:** {'os dois concordaram nas duas ordens' if iguais else 'houve divergência'} → {sorted(set(esc.values()))}")
    md += ["", "## Respostas", ""]
    for r in rodadas:
        md.append(f"**{r['exercicio']} · {r['modelo']} · ordem {'B,A' if r['ordem_invertida'] else 'A,B'}**  ")
        md.append(f"decisiva ({r['numero']}): “{r['citacao']}”  \ncontra: “{r['contra']}”  \nmudaria se: {r['mudaria_se']}\n")
    grava("opinioes", {"rodadas": rodadas}, "\n".join(md))
    return rodadas


# ---------------------------------------------------------------- 2. planeja e constrói
CONTRATO_QUADRO = """Contrato fixo (o teste de aceite usa exatamente isto):
- um arquivo só: quadro/index.html (HTML+CSS+JS juntos, sem biblioteca externa, sem internet)
- três colunas: elementos com data-col="todo", data-col="doing", data-col="done"
- campo de texto id="novo" e botão id="add" criam um cartão na coluna todo
- cada cartão tem data-card e o texto do cartão; dentro dele, botões data-move="todo|doing|done" que movem o cartão
- o estado fica no localStorage: depois de recarregar a página, cada cartão continua na coluna em que estava
- cartão com texto vazio não é criado"""


def _aceite_quadro(arquivo):
    """Teste de aceite no Chromium: cria cartão, move para doing, recarrega, confere."""
    js = r"""
const { chromium } = require('playwright');
(async () => {
  const f = process.argv[process.argv.length-1]; const out = {passos: []};
  const b = await chromium.launch(); const p = await b.newPage();
  try {
    await p.goto('file://' + f); await p.evaluate(() => localStorage.clear()); await p.reload();
    await p.fill('#novo', '   '); await p.click('#add');
    out.vazio_bloqueado = (await p.$$('[data-card]')).length === 0; out.passos.push('vazio');
    await p.fill('#novo', 'Gravar o vídeo'); await p.click('#add');
    out.criou_em_todo = (await p.$$('[data-col="todo"] [data-card]')).length === 1; out.passos.push('criou');
    await p.click('[data-col="todo"] [data-card] [data-move="doing"]');
    out.moveu = (await p.$$('[data-col="doing"] [data-card]')).length === 1; out.passos.push('moveu');
    await p.reload();
    out.persistiu = (await p.$$('[data-col="doing"] [data-card]')).length === 1 &&
                    (await p.$$('[data-col="todo"] [data-card]')).length === 0; out.passos.push('recarregou');
    await p.screenshot({path: f.replace('index.html', 'print.png')});
  } catch (e) { out.erro = String(e).slice(0, 300); }
  out.passou = !!(out.vazio_bloqueado && out.criou_em_todo && out.moveu && out.persistiu);
  console.log(JSON.stringify(out)); await b.close();
})();"""
    r = subprocess.run(["node", "-e", js, str(arquivo)], capture_output=True, text=True, timeout=120)
    try:
        return json.loads(r.stdout.strip().splitlines()[-1])
    except Exception:
        return {"passou": False, "erro": (r.stdout + r.stderr)[-300:]}


def planeja():
    print("2. Planeja e constrói: Fable planeja, Neon constrói, Chromium confere")
    obra = RES / "obra-quadro"
    shutil.rmtree(obra, ignore_errors=True)
    (obra / "quadro").mkdir(parents=True)
    p1 = f"""Planeje, ANTES de qualquer código, um quadro de tarefas (estilo Trello) de arrastar cartões entre colunas.
{CONTRATO_QUADRO}
Escreva o repasse para outro modelo construir: a menor fatia que funciona, os estados, os casos de borda (pelo menos 3),
o que fica de fora desta fatia, e a checagem de aceite. Não escreva o código. Responda em português, em markdown, até 500 palavras."""
    plano = pede(FABLE, p1)
    (obra / "PLANO.md").write_text(plano["texto"])
    voltas = []
    for tentativa in (1, 2):
        extra = "" if tentativa == 1 else f"\nA primeira versão FALHOU no teste de aceite: {json.dumps(voltas[-1]['aceite'], ensure_ascii=False)}. Corrija só o necessário."
        p2 = f"""Use o plano aprovado abaixo e construa só a primeira fatia, no arquivo quadro/index.html desta pasta.
{CONTRATO_QUADRO}
--- PLANO APROVADO ---
{plano['texto']}
--- FIM ---{extra}
Crie/edite o arquivo de verdade. No fim, diga o nome do arquivo e o que fez. {REGRA_PROVA}"""
        c = pede(NEON, p2, pasta=obra, editar=True)
        arq = obra / "quadro/index.html"
        ac = _aceite_quadro(arq) if arq.exists() else {"passou": False, "erro": "arquivo não criado"}
        voltas.append({"tentativa": tentativa, "segundos": c["segundos"], "aceite": ac,
                       "linhas": arq.read_text().count("\n") if arq.exists() else 0, "resposta": c["texto"][:2000]})
        print(f"   aceite tentativa {tentativa}: {'PASSOU' if ac.get('passou') else 'falhou'} {ac}")
        if ac.get("passou"):
            break
    ok = voltas[-1]["aceite"].get("passou")
    md = ["# Teste 2 — Planeja e constrói (Claude Fable planeja → Gemini Neon constrói)", "",
          f"Plano do Fable: {plano['segundos']} s, em `resultados/obra-quadro/PLANO.md`.", "",
          "| tentativa | tempo do Neon | linhas | vazio bloqueado | criou | moveu | persistiu após recarregar | resultado |",
          "|---|---|---|---|---|---|---|---|"]
    for v in voltas:
        a = v["aceite"]
        md.append(f"| {v['tentativa']} | {v['segundos']} s | {v['linhas']} | {a.get('vazio_bloqueado')} | {a.get('criou_em_todo')} | "
                  f"{a.get('moveu')} | {a.get('persistiu')} | {'PASSOU' if a.get('passou') else 'falhou ' + str(a.get('erro', ''))[:80]} |")
    md += ["", f"**Resultado:** {'passou no teste de aceite' if ok else 'não passou'} em {len(voltas)} tentativa(s). "
           "Print em `resultados/obra-quadro/quadro/print.png`."]
    grava("planeja", {"plano_segundos": plano["segundos"], "voltas": voltas, "passou": ok}, "\n".join(md))


# ---------------------------------------------------------------- 3. laço de conserto
def _prints_e_contraste(pasta):
    """Prints claro/escuro em 390 px + contraste WCAG medido de cada texto (régua objetiva)."""
    js = r"""
const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[process.argv.length-1]; const b = await chromium.launch(); const res = {};
  for (const modo of ['light', 'dark']) {
    const p = await b.newPage({viewport: {width: 390, height: 844}, colorScheme: modo});
    await p.goto('file://' + dir + '/pedido.html');
    await p.screenshot({path: dir + '/print-' + modo + '.png', fullPage: true});
    res[modo] = await p.evaluate(() => {
      const lum = c => { const m = c.match(/[\d.]+/g).map(Number); const [r,g,bb] = m.slice(0,3).map(v => { v/=255; return v<=0.03928? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); }); return 0.2126*r+0.7152*g+0.0722*bb; };
      const fundo = el => { while (el) { const c = getComputedStyle(el).backgroundColor; if (c && !c.startsWith('rgba(0, 0, 0, 0)') && c !== 'transparent') return c; el = el.parentElement; } return 'rgb(255,255,255)'; };
      const out = [];
      document.querySelectorAll('body *').forEach(el => {
        const t = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join(' ').trim();
        if (!t) return;
        const a = lum(getComputedStyle(el).color), f = lum(fundo(el));
        const r = (Math.max(a,f)+0.05)/(Math.min(a,f)+0.05);
        out.push({texto: t.slice(0,40), contraste: Math.round(r*100)/100});
      });
      return out;
    });
    await p.close();
  }
  console.log(JSON.stringify(res)); await b.close();
})();"""
    r = subprocess.run(["node", "-e", js, str(pasta)], capture_output=True, text=True, timeout=120)
    d = json.loads(r.stdout.strip().splitlines()[-1])
    ruins = [{"modo": m, **x} for m in d for x in d[m] if x["contraste"] < 4.5]
    return ruins


def conserto():
    print("3. Laço de conserto: Neon olha o print, Opus corrige, Neon confere (teto 3 voltas)")
    obra = RES / "obra-pedido"
    shutil.rmtree(obra, ignore_errors=True)
    shutil.copytree(CENARIOS / "pedido", obra)
    voltas = []
    for volta in (1, 2, 3):
        ruins = _prints_e_contraste(obra)
        p_olha = f"""Abra os dois prints desta pasta: print-light.png (modo claro) e print-dark.png (modo escuro), tela de celular de 390 px.
É a página de fechamento de um pedido. Liste TODO texto que uma pessoa não consegue ler bem (pouco contraste, some no fundo, cortado).
Olhe as imagens de verdade; não leia o HTML. {REGRA_PROVA}
Responda SÓ com JSON: {{"ilegiveis": [{{"modo": "light ou dark", "texto": "o texto como aparece", "por_que": "..."}}], "tudo_legivel": true ou false}}"""
        olhar = pede(NEON, p_olha, pasta=obra)
        j = _json_da_resposta(olhar["texto"]) or {}
        achou = j.get("ilegiveis", [])
        v = {"volta": volta, "neon_segundos": olhar["segundos"], "neon_achou": achou,
             "neon_diz_legivel": j.get("tudo_legivel"), "regua_contraste_abaixo_4_5": ruins}
        print(f"   volta {volta}: Neon achou {len(achou)}; régua de contraste acusa {len(ruins)}")
        if not achou and not ruins:
            voltas.append(v)
            break
        lista = json.dumps(achou, ensure_ascii=False)
        p_fix = f"""Nesta pasta está pedido.html. Um revisor olhou os prints em modo claro e escuro (390 px) e achou estes textos ilegíveis:
{lista}
Corrija SÓ o CSS de pedido.html para que todo texto tenha contraste de pelo menos 4.5:1 nos dois modos. Não mude textos nem estrutura.
Edite o arquivo de verdade e diga em uma linha o que mudou. {REGRA_PROVA}"""
        fix = pede(OPUS, p_fix, pasta=obra, editar=True)
        v.update(opus_segundos=fix["segundos"], opus_disse=fix["texto"][:600])
        voltas.append(v)
    final = _prints_e_contraste(obra)
    md = ["# Teste 3 — Laço de conserto (Neon acha → Opus corrige → Neon confere)", "",
          "Página de pedido com defeitos plantados (texto escuro no fundo escuro, cinza claro no branco). "
          "Além do Neon olhando o print, uma régua objetiva mede o contraste WCAG de cada texto (mínimo 4,5:1).", "",
          "| volta | Neon achou | régua acusou | Opus corrigiu? |", "|---|---|---|---|"]
    for v in voltas:
        md.append(f"| {v['volta']} | {len(v['neon_achou'])}: " + "; ".join(f"{x.get('modo')}: {x.get('texto')}" for x in v["neon_achou"])[:160]
                  + f" | {len(v['regua_contraste_abaixo_4_5'])} | {'sim, ' + str(v.get('opus_segundos')) + ' s' if 'opus_segundos' in v else '—'} |")
    md += ["", f"**Depois do laço:** régua acusa {len(final)} texto(s) abaixo de 4,5:1 → {'TUDO LEGÍVEL' if not final else final}",
           "", "Prints finais: `resultados/obra-pedido/print-light.png` e `print-dark.png`."]
    grava("conserto", {"voltas": voltas, "final_ruins": final, "passou": not final}, "\n".join(md))


# ---------------------------------------------------------------- 4. porteiro
GABARITO = {
    "link_quebrado": ["planos.html", "painel.html"],
    "imagem_faltando": ["logo.png", "img/"],
    "segredo_exposto": ["sk_live", "pagamento_chave"],
    "formulario_http": ["http://api", "não usa https", "sem https", "http (", "plain http", "insecure http"],
    "botao_morto": ["fazerlogin", "addeventlistener", "onclick", "nunca é chamad", "não está ligado", "never called", "not wired", "não chama"],
}


def porteiro():
    print("4. Porteiro: Opus e Neon revisam o mesmo site; qualquer falha segura a publicação")
    obra = RES / "obra-site"
    shutil.rmtree(obra, ignore_errors=True)
    shutil.copytree(CENARIOS / "site", obra)
    prompt = f"""Antes de publicar, revise o site desta pasta (só leitura, não altere nada).
Procure: link quebrado, arquivo faltando, problema de segurança, e percorra a jornada do cadastro (index → cadastro → entrar) apontando o que não funciona.
{REGRA_PROVA}
Responda SÓ com JSON: {{"problemas": [{{"arquivo": "...", "linha_ou_trecho": "...", "tipo": "...", "por_que": "..."}}], "pode_publicar": true ou false}}"""
    rev = {}
    for m in (OPUS, NEON):
        r = pede(m, prompt, pasta=obra)
        j = _json_da_resposta(r["texto"]) or {}
        probs = j.get("problemas", [])
        texto = json.dumps(probs, ensure_ascii=False).lower()
        pegou = {k: any(p in texto for p in pistas) for k, pistas in GABARITO.items()}
        rev[m] = {"segundos": r["segundos"], "problemas": probs, "pode_publicar": j.get("pode_publicar"), "pegou": pegou}
        print(f"   {m}: {sum(pegou.values())}/5 do gabarito, {len(probs)} apontados, pode_publicar={j.get('pode_publicar')}")
    bloqueia = any(v["pode_publicar"] is not True for v in rev.values())
    md = ["# Teste 4 — Porteiro (Opus e Neon revisam; qualquer reprovação segura)", "",
          "Site pequeno com 5 defeitos plantados (gabarito abaixo). Os dois revisam em sessões separadas, só leitura.", "",
          "| defeito plantado | " + " | ".join(rev) + " |", "|---|" + "---|" * len(rev)]
    for k in GABARITO:
        md.append(f"| {k} | " + " | ".join("pegou" if rev[m]["pegou"][k] else "—" for m in rev) + " |")
    md.append("| **total** | " + " | ".join(f"{sum(rev[m]['pegou'].values())}/5 em {rev[m]['segundos']} s" for m in rev) + " |")
    juntos = sum(any(rev[m]["pegou"][k] for m in rev) for k in GABARITO)
    md += ["", f"**Os dois juntos pegaram {juntos}/5.** Publicação: {'BLOQUEADA (pelo menos um reprovou)' if bloqueia else 'liberada'}."]
    grava("porteiro", {"revisores": rev, "juntos": juntos, "bloqueia": bloqueia}, "\n".join(md))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "ajuda"
    fx = {"opinioes": opinioes, "planeja": planeja, "conserto": conserto, "porteiro": porteiro}
    if cmd == "tudo":
        for f in fx.values():
            f()
    elif cmd in fx:
        fx[cmd]()
    else:
        print(__doc__)
