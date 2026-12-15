import json
import re
import shutil
import sys
from dataclasses import dataclass
from html import escape
from pathlib import Path
from unicodedata import normalize

from markdown_it import MarkdownIt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diagrams import render_diagram
from highlight import highlight_python


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
OUTPUT = ROOT / "dist"
MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable("table")


@dataclass(frozen=True)
class Block:
    number: int
    slug: str
    title: str
    description: str
    weight_pct: int
    exam_questions: str


BLOCKS = (
    Block(
        1, "bloco-1-fundamentos", "Fundamentos de Python",
        "Da estrutura de um programa aos tipos, operadores, precedência e entrada/saída no console.",
        18, "5–6 questões",
    ),
    Block(
        2, "bloco-2-controle-de-fluxo", "Controle de fluxo",
        "Decisões com if, range(), loops aninhados, while-else, for-else, break, continue e pass.",
        29, "8–9 questões",
    ),
    Block(
        3, "bloco-3-colecoes", "Coleções de dados",
        "Listas, slicing, aliasing vs cópia rasa, tuplas, dicionários e strings.",
        25, "7–8 questões",
    ),
    Block(
        4, "bloco-4-funcoes-e-excecoes", "Funções e exceções",
        "Parâmetros, retorno, geradores, escopo, recursão e hierarquia de exceções.",
        28, "8–9 questões",
    ),
)

NAV_ITEMS = (
    ("index", "./index.html#blocos", "Blocos"),
    ("revisao-rapida", "./revisao-rapida.html", "Revisão rápida"),
    ("simulado", "./simulado.html", "Simulado"),
    ("flashcards", "./flashcards.html", "Flashcards"),
)


def slugify(text: str, anchors: set[str]) -> str:
    ascii_text = normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-") or "secao"
    anchor = slug
    suffix = 2
    while anchor in anchors:
        anchor = f"{slug}-{suffix}"
        suffix += 1
    anchors.add(anchor)
    return anchor


def safe_json_script(element_id: str, payload: object) -> str:
    raw = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    return f'<script id="{element_id}" type="application/json">{raw}</script>'


def render_inline_md(text: str) -> str:
    return MARKDOWN.renderInline(text)


def page(title: str, description: str, content: str, active: str = "") -> str:
    nav_links = []
    for key, href, label in NAV_ITEMS:
        current = ' aria-current="page"' if key == active else ""
        nav_links.append(f'<a href="{href}"{current}>{label}</a>')

    return f'''<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description)}">
  <title>{escape(title)}</title>
  <link rel="stylesheet" href="./styles.css">
</head>
<body>
  <a class="skip" href="#conteudo">Pular para o conteúdo</a>
  <header class="site-header">
    <div class="shell topbar">
      <a class="brand" href="./index.html"><span aria-hidden="true">&gt;_</span> Estudos PCEP</a>
      <nav class="topnav" aria-label="Navegação principal">{''.join(nav_links)}</nav>
    </div>
  </header>
  {content}
  <footer class="shell footer">
    <span>Guia de estudos para a certificação PCEP-30-02</span>
    <span class="footer-links">
      <a href="./revisao-rapida.html">Revisão rápida</a> ·
      <a href="./simulado.html">Simulado</a> ·
      <a href="./flashcards.html">Flashcards</a>
    </span>
  </footer>
  <script src="./app.js" defer></script>
</body>
</html>
'''


def _configure_markdown_renderers() -> None:
    def render_fence(tokens, idx, options, env):
        token = tokens[idx]
        info = (token.info or "").strip().split()
        lang = info[0].lower() if info else ""
        content = token.content

        if lang == "diagram":
            return render_diagram(content)
        if lang in ("python", "py"):
            highlighted = highlight_python(content)
            return f'<pre class="lang-python"><code class="language-python">{highlighted}</code></pre>\n'
        cls = f' class="language-{escape(lang)}"' if lang else ""
        return f"<pre><code{cls}>{escape(content)}</code></pre>\n"

    MARKDOWN.renderer.rules["fence"] = render_fence


def _enhance_callouts(html: str) -> str:
    def classify(match: re.Match[str]) -> str:
        inner = match.group(1)
        plain = re.sub(r"<[^>]+>", "", inner).lstrip().lower()
        if plain.startswith(("erro", "atenção")):
            cls = "callout callout-error"
        elif plain.startswith("pegadinha"):
            cls = "callout callout-trap"
        elif plain.startswith(("resumo", "lembrete", "dica")):
            cls = "callout callout-tip"
        else:
            cls = "callout"
        return f'<blockquote class="{cls}">{inner}</blockquote>'

    return re.sub(r"<blockquote>([\s\S]*?)</blockquote>", classify, html)


def _collapse_review_answers(html: str) -> str:
    """Wrap each Resposta: block inside Perguntas de revisão in native <details>."""
    marker = re.search(r'<h2 id="perguntas-de-revisao">', html)
    if not marker:
        return html

    start = marker.start()
    next_h2 = re.search(r"<h2\b", html[marker.end():])
    end = marker.end() + next_h2.start() if next_h2 else len(html)

    section = html[start:end]
    # Split by question headings (<h3>) so every answer block stays scoped to its question.
    parts = re.split(r"(<h3\b[^>]*>[\s\S]*?</h3>)", section)
    out = [parts[0]]
    for idx in range(1, len(parts), 2):
        heading = parts[idx]
        body = parts[idx + 1] if idx + 1 < len(parts) else ""
        ans_match = re.search(r"<p>Resposta:</p>", body)
        if ans_match:
            before = body[:ans_match.start()]
            after = body[ans_match.end():].strip()
            body = (
                f"{before}"
                f'<details class="answer">'
                f"<summary>Ver resposta e explicação</summary>"
                f'<div class="answer-body">{after}</div>'
                f"</details>\n"
            )
        out.append(heading + body)

    return html[:start] + "".join(out) + html[end:]


def _enhance_checklist(html: str, block: Block) -> str:
    marker = re.search(r'<h2 id="checklist-final">', html)
    if not marker:
        return html

    start = marker.start()
    section = html[start:]
    counter = 0

    def wrap_item(match: re.Match[str]) -> str:
        nonlocal counter
        counter += 1
        item_html = match.group(1)
        cid = f"b{block.number}-{counter}"
        return (
            f'<li class="check-item">'
            f'<label><input type="checkbox" data-check="{cid}" data-block="{block.number}">'
            f'<span>{item_html}</span></label></li>'
        )

    section = re.sub(r"<li>([\s\S]*?)</li>", wrap_item, section)
    header_bar = (
        f'<div class="checklist-meta" data-checklist-block="{block.number}" data-total="{counter}">'
        f'<span class="checklist-status">Progresso do bloco: <strong>0/{counter}</strong></span>'
        f'<a class="mini-cta" href="./simulado.html?modo=bloco&amp;bloco={block.number}">'
        f"Testar domínio no simulado ({block.exam_questions}) →</a>"
        f"</div>"
    )
    section = section.replace("<ul>", f'{header_bar}<ul class="interactive-checklist">', 1)
    return html[:start] + section


def render_markdown(source: str, block: Block) -> tuple[str, str, int]:
    tokens = MARKDOWN.parse(source)
    if tokens and tokens[0].type == "heading_open" and tokens[0].tag == "h1":
        tokens = tokens[3:]

    toc_groups: list[tuple[str, str, list[tuple[str, str]]]] = []
    anchors: set[str] = set()

    for index, token in enumerate(tokens):
        if token.type != "heading_open" or token.tag not in ("h2", "h3"):
            continue
        heading = tokens[index + 1]
        anchor = slugify(heading.content, anchors)
        token.attrSet("id", anchor)
        label = MARKDOWN.renderer.renderInline(heading.children, MARKDOWN.options, {})
        if token.tag == "h2":
            toc_groups.append((anchor, label, []))
        elif token.tag == "h3" and toc_groups:
            # Skip individual question numbers inside Perguntas de revisão to keep TOC scannable
            if toc_groups[-1][0] != "perguntas-de-revisao":
                toc_groups[-1][2].append((anchor, label))

    toc_items = []
    for h2_anchor, h2_label, children in toc_groups:
        sub_html = ""
        if children:
            sub_links = "".join(
                f'<li><a href="#{sub_a}">{sub_l}</a></li>'
                for sub_a, sub_l in children
            )
            sub_html = f'<ul class="toc-sub">{sub_links}</ul>'
        toc_items.append(
            f'<li class="toc-group"><a class="toc-h2" href="#{h2_anchor}">{h2_label}</a>{sub_html}</li>'
        )

    raw_html = MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})
    html = _enhance_callouts(raw_html)
    html = _collapse_review_answers(html)
    html = _enhance_checklist(html, block)
    checklist_count = html.count('class="check-item"')
    return html, "\n".join(toc_items), checklist_count


def extract_traps(block: Block) -> list[str]:
    source = (ROOT / f"{block.slug}.md").read_text(encoding="utf-8")
    match = re.search(r"## Pegadinhas de prova\s*\n([\s\S]*?)(?:\n## |\Z)", source)
    if not match:
        return []
    traps = []
    for line in match.group(1).splitlines():
        stripped = line.strip()
        if stripped.startswith("- "):
            traps.append(render_inline_md(stripped[2:].strip()))
    return traps


def home(questions: list[dict], flashcards: list[dict], checklist_totals: dict[int, int]) -> str:
    q_counts = {b.number: sum(1 for q in questions if q["block"] == b.number) for b in BLOCKS}
    cards = "\n".join(
        f'''<li><a class="block-card" href="./{block.slug}.html">
          <div class="card-top">
            <span class="label">Bloco {block.number}</span>
            <span class="weight-pill">{block.weight_pct}% da prova</span>
          </div>
          <h3>{escape(block.title)}</h3>
          <p>{escape(block.description)}</p>
          <div class="card-foot">
            <span>{q_counts[block.number]} questões no banco</span>
            <span class="card-progress" data-block-progress="{block.number}" data-total="{checklist_totals[block.number]}">0/{checklist_totals[block.number]} checklist</span>
          </div>
        </a></li>'''
        for block in BLOCKS
    )
    teaser_code = highlight_python("print(2 ** 3 ** 2)\nprint(-2 ** 2)")
    description = (
        "Guia de estudos completo para a certificação PCEP-30-02 com 4 blocos, "
        "simulado cronometrado, flashcards com repetição espaçada e revisão rápida."
    )
    return page("Estudos PCEP | Guia de estudos PCEP-30-02", description, f'''
  <main class="shell home" id="conteudo" tabindex="-1">
    <section class="hero">
      <div>
        <p class="label">Certificação Python · PCEP-30-02</p>
        <h1>Guia de estudos para a PCEP</h1>
        <p class="intro">Domine os 4 blocos do exame com foco em semântica, pegadinhas clássicas, prática ativa e retenção de longo prazo.</p>
        <div class="exam-pills" aria-label="Formato do exame PCEP-30-02">
          <span>30 questões</span>
          <span>40 minutos</span>
          <span>70% aprovação (21/30)</span>
          <span>{len(questions)} questões práticas</span>
          <span>{len(flashcards)} flashcards SRS</span>
        </div>
        <div class="hero-actions">
          <a class="button" href="./{BLOCKS[0].slug}.html">Começar pelo bloco 1</a>
          <a class="button button-secondary" href="./simulado.html">Fazer simulado</a>
        </div>
      </div>
      <div class="practice">
        <p class="label">Desafio rápido (Active Recall)</p>
        <p>Antes de abrir a resposta, preveja a saída exata:</p>
        <pre class="lang-python"><code class="language-python">{teaser_code}</code></pre>
        <details class="teaser-answer">
          <summary>Revelar resposta e explicação</summary>
          <div class="teaser-body">
            <p><strong>Saída:</strong> <code>512</code> e <code>-4</code>.</p>
            <p><code>**</code> associa da direita para a esquerda (<code>2 ** (3 ** 2)</code>) e vence o <code>-</code> unário (<code>-(2 ** 2)</code>).</p>
          </div>
        </details>
        <a class="teaser-link" href="./simulado.html">Treinar mais {len(questions)} questões →</a>
      </div>
    </section>

    <section class="progress-strip" id="progresso" aria-label="Seu progresso local" data-total-checks="{sum(checklist_totals.values())}" data-total-questions="{len(questions)}" data-total-cards="{len(flashcards)}">
      <div class="stat-box"><span class="stat-label">Checklist</span><strong data-stat="checks">0 / {sum(checklist_totals.values())}</strong></div>
      <div class="stat-box"><span class="stat-label">Questões acertadas</span><strong data-stat="questions">0 / {len(questions)}</strong></div>
      <div class="stat-box"><span class="stat-label">Caderno de erros</span><strong data-stat="errors">0 pendentes</strong></div>
      <div class="stat-box"><span class="stat-label">Flashcards vencidos</span><strong data-stat="due">{len(flashcards)} hoje</strong></div>
    </section>

    <section class="blocks" id="blocos" aria-labelledby="titulo-blocos">
      <div class="section-head">
        <h2 id="titulo-blocos">Blocos de estudo (com peso na prova)</h2>
        <p class="section-note">Blocos 2 (29%) e 4 (28%) somam 57% do exame — priorize revisão ativa neles.</p>
      </div>
      <ol class="block-grid">{cards}</ol>
    </section>

    <section class="tools" aria-labelledby="titulo-ferramentas">
      <h2 id="titulo-ferramentas">Prática ativa e memorização</h2>
      <div class="tools-grid">
        <a class="tool-card" href="./simulado.html">
          <span class="label">Testing Effect + Interleaving</span>
          <h3>Prática &amp; Simulado PCEP</h3>
          <p>{len(questions)} questões (incluindo múltipla seleção e integradoras), modo simulado oficial (30q / 40 min) ponderado por bloco e caderno automático de erros.</p>
        </a>
        <a class="tool-card" href="./flashcards.html">
          <span class="label">Repetição Espaçada (Leitner)</span>
          <h3>Flashcards de Memorização</h3>
          <p>{len(flashcards)} flashcards sobre precedência, bitwise, exceções, slicing e pegadinhas — com caixas de revisão no navegador e exportação para Anki.</p>
        </a>
        <a class="tool-card" href="./revisao-rapida.html">
          <span class="label">Dual Coding · Véspera de prova</span>
          <h3>Folha de Revisão Rápida</h3>
          <p>Todas as tabelas comparativas, hierarquia visual de exceções e as pegadinhas dos 4 blocos consolidados e filtráveis em uma única página.</p>
        </a>
      </div>
    </section>
  </main>''', active="index")


def block_page(index: int, questions: list[dict]) -> tuple[str, int]:
    block = BLOCKS[index]
    source = (ROOT / f"{block.slug}.md").read_text(encoding="utf-8")
    article, sections, checklist_count = render_markdown(source, block)
    q_count = sum(1 for q in questions if q["block"] == block.number)

    block_links = []
    for entry in BLOCKS:
        current = ' aria-current="page"' if entry == block else ""
        block_links.append(
            f'<li><a href="./{entry.slug}.html"{current}>{entry.number}. {escape(entry.title)} '
            f'<span class="nav-weight">{entry.weight_pct}%</span></a></li>'
        )

    previous = ""
    if index > 0:
        previous = f'<a href="./{BLOCKS[index - 1].slug}.html" rel="prev">← Bloco anterior</a>'
    next_link = '<a href="./simulado.html" rel="next">Fazer simulado completo →</a>'
    if index + 1 < len(BLOCKS):
        next_link = f'<a href="./{BLOCKS[index + 1].slug}.html" rel="next">Próximo bloco →</a>'

    html = page(f"{block.title} | Estudos PCEP", block.description, f'''
  <main class="shell lesson" id="conteudo" tabindex="-1">
    <header class="lesson-header">
      <div class="lesson-meta">
        <span class="label">Bloco {block.number} de {len(BLOCKS)}</span>
        <span class="weight-pill">{block.weight_pct}% da prova ({block.exam_questions})</span>
      </div>
      <h1>{escape(block.title)}</h1>
      <p class="intro">{escape(block.description)}</p>
      <div class="quick-jumps" aria-label="Atalhos do bloco">
        <a href="#pegadinhas-de-prova">Pegadinhas</a>
        <a href="#perguntas-de-revisao">Perguntas de revisão</a>
        <a href="#checklist-final">Checklist</a>
        <a class="jump-accent" href="./simulado.html?modo=bloco&amp;bloco={block.number}">Treinar {q_count} questões →</a>
        <a href="./flashcards.html?bloco={block.number}">Flashcards do bloco</a>
      </div>
    </header>
    <div class="lesson-layout">
      <aside class="sidebar">
        <div class="sidebar-search">
          <label class="sr-only" for="toc-filter">Filtrar tópicos do bloco</label>
          <input id="toc-filter" type="search" placeholder="Filtrar tópicos..." autocomplete="off">
        </div>
        <nav aria-label="Sumário do bloco">
          <p>Sumário</p>
          <ul class="toc-list">{sections}</ul>
        </nav>
        <nav aria-label="Blocos de estudo">
          <p>Blocos de estudo</p>
          <ul>{''.join(block_links)}</ul>
        </nav>
      </aside>
      <article class="article" aria-label="{escape(block.title)}">
        {article}
        <nav class="pagination" aria-label="Continuar estudando">{previous}{next_link}</nav>
      </article>
    </div>
  </main>''', active="index")
    return html, checklist_count


def cheatsheet_page() -> str:
    trap_items = []
    for block in BLOCKS:
        for trap in extract_traps(block):
            trap_items.append(
                f'<li class="trap-item" data-block="{block.number}">'
                f'<span class="trap-badge">Bloco {block.number}</span>'
                f'<span>{trap}</span></li>'
            )

    html = page(
        "Folha de Revisão Rápida | Estudos PCEP",
        "Resumo consolidado para véspera da prova PCEP-30-02: precedência, coleções, exceções e todas as pegadinhas.",
        f'''
  <main class="shell lesson" id="conteudo" tabindex="-1">
    <header class="lesson-header">
      <div class="lesson-meta">
        <span class="label">Véspera de prova · Dual Coding</span>
        <span class="weight-pill">30 questões · 40 min · 70%</span>
      </div>
      <h1>Folha de Revisão Rápida (PCEP-30-02)</h1>
      <p class="intro">Todas as tabelas de alta memorização, fórmulas mentais e pegadinhas dos 4 blocos em uma única tela.</p>
    </header>

    <div class="cheatsheet-grid">
      <section class="cheat-card">
        <h2>Pesos do exame</h2>
        <table>
          <thead><tr><th>Bloco</th><th>Peso</th><th>~Questões</th></tr></thead>
          <tbody>
            <tr><td><a href="./bloco-1-fundamentos.html">1. Fundamentos</a></td><td>18%</td><td>5–6</td></tr>
            <tr><td><a href="./bloco-2-controle-de-fluxo.html">2. Controle de fluxo</a></td><td><strong>29%</strong></td><td><strong>8–9</strong></td></tr>
            <tr><td><a href="./bloco-3-colecoes.html">3. Coleções</a></td><td>25%</td><td>7–8</td></tr>
            <tr><td><a href="./bloco-4-funcoes-e-excecoes.html">4. Funções e exceções</a></td><td><strong>28%</strong></td><td><strong>8–9</strong></td></tr>
          </tbody>
        </table>
      </section>

      <section class="cheat-card">
        <h2>Fórmulas mentais (Bloco 1)</h2>
        <ul>
          <li><code>**</code>: direita → esquerda (<code>2 ** 3 ** 2 == 512</code>) e vence unário (<code>-2 ** 2 == -4</code>).</li>
          <li><code>/</code> sempre retorna <code>float</code>; <code>//</code> faz <code>floor</code> (<code>-5 // 2 == -3</code>).</li>
          <li><code>%</code> mantém sinal do divisor: <code>a == (a // b) * b + (a % b)</code> (<code>-5 % 2 == 1</code>).</li>
          <li><code>~x == -(x + 1)</code>; <code>x &lt;&lt; n == x * 2**n</code>; <code>x &gt;&gt; n == x // 2**n</code>.</li>
          <li><strong>Falsy:</strong> <code>False</code>, <code>None</code>, <code>0</code>, <code>0.0</code>, <code>""</code>, <code>[]</code>, <code>()</code>, <code>{{}}</code>. Resto é truthy (inclusive <code>"False"</code> e <code>[0]</code>).</li>
          <li><code>bool</code> é subclasse de <code>int</code> (<code>True == 1</code>, <code>True + True == 2</code>, <code>1 is True</code> é <code>False</code>).</li>
        </ul>
      </section>

      <section class="cheat-card cheat-wide">
        <h2>Precedência (1 = mais forte → 13 = mais fraco)</h2>
        <table>
          <thead><tr><th>#</th><th>Operadores</th><th>Binding</th><th>Exemplo crítico</th></tr></thead>
          <tbody>
            <tr><td>1</td><td><code>(...)</code></td><td>—</td><td>Sempre primeiro</td></tr>
            <tr><td>2</td><td><code>**</code></td><td><strong>Dir → Esq</strong></td><td><code>2 ** 3 ** 2 == 512</code></td></tr>
            <tr><td>3</td><td><code>+x</code>, <code>-x</code>, <code>~x</code></td><td>Dir → Esq</td><td><code>-2 ** 2 == -4</code></td></tr>
            <tr><td>4</td><td><code>*</code>, <code>/</code>, <code>//</code>, <code>%</code></td><td>Esq → Dir</td><td><code>9 % 6 % 2 == 1</code></td></tr>
            <tr><td>5</td><td><code>+</code>, <code>-</code></td><td>Esq → Dir</td><td>Vence shifts (<code>1 &lt;&lt; 2 + 1 == 8</code>)</td></tr>
            <tr><td>6–9</td><td><code>&lt;&lt; &gt;&gt;</code> → <code>&amp;</code> → <code>^</code> → <code>|</code></td><td>Esq → Dir</td><td><code>&amp;</code> vence <code>^</code> que vence <code>|</code></td></tr>
            <tr><td>10</td><td><code>== != &lt; &lt;= &gt; &gt;= in is</code></td><td>Encadeado</td><td><code>1 &lt; 2 &lt; 3 == 3</code> → <code>True</code></td></tr>
            <tr><td>11–13</td><td><code>not</code> → <code>and</code> → <code>or</code></td><td><code>and</code>/<code>or</code> curto-circuito</td><td><code>0 or "a" and "b" == "b"</code></td></tr>
          </tbody>
        </table>
      </section>

      <section class="cheat-card">
        <h2>Controle de fluxo (Bloco 2)</h2>
        <ul>
          <li><code>else</code> em <code>for</code>/<code>while</code> roda sempre que <strong>não houver <code>break</code></strong> — inclusive com <strong>0 iterações</strong>!</li>
          <li><code>break</code> sai só do laço <strong>mais interno</strong> e cancela o <code>else</code> daquele laço.</li>
          <li><code>continue</code> pula a iteração atual e <strong>não</strong> cancela o <code>else</code>.</li>
          <li><code>range(5, 1)</code> e <code>range(1, 5, -1)</code> são vazios; <code>step=0</code> → <code>ValueError</code>; <code>float</code> → <code>TypeError</code>.</li>
          <li>Após <code>for i in range(3)</code>: <code>i == 2</code>. Após <code>while i &lt; 3: i += 1</code>: <code>i == 3</code>.</li>
        </ul>
      </section>

      <section class="cheat-card">
        <h2>Escopo e funções (Bloco 4)</h2>
        <ul>
          <li>Sem <code>return</code> ou <code>return</code> vazio → <code>None</code>; <code>return a, b</code> → <code>tuple</code>.</li>
          <li>Default mutável (<code>box=[]</code>) é criado <strong>1 vez no <code>def</code></strong> e compartilhado.</li>
          <li><code>lst.append(1)</code> muta fora; <code>lst = [9]</code> só reatribui o parâmetro local.</li>
          <li>Ler global e depois atribuir sem <code>global</code> → <code>UnboundLocalError</code>.</li>
          <li><code>except:</code> (sem tipo) fora do último lugar → <code>SyntaxError</code>.</li>
          <li><code>except Exception</code> <strong>não</strong> captura <code>SystemExit</code> nem <code>KeyboardInterrupt</code>.</li>
        </ul>
      </section>

      <section class="cheat-card cheat-wide">
        <h2>Coleções e retorno de métodos (Bloco 3)</h2>
        <table>
          <thead><tr><th>Operação / Tipo</th><th>Mutável?</th><th>Retorno / Comportamento</th><th>Pegadinha</th></tr></thead>
          <tbody>
            <tr><td><code>list</code> <code>[1, 2]</code></td><td>Sim</td><td><code>sort</code>, <code>reverse</code>, <code>append</code>, <code>extend</code>, <code>insert</code>, <code>remove</code> retornam <code>None</code></td><td><code>pop()</code> retorna o item; <code>insert(-1, x)</code> entra antes do último</td></tr>
            <tr><td><code>tuple</code> <code>(1,)</code> / <code>1,</code></td><td>Não</td><td>A <strong>vírgula</strong> cria a tupla</td><td><code>(1)</code> é <code>int</code>; lista dentro da tupla ainda muta</td></tr>
            <tr><td><code>dict</code> <code>{{"a": 1}}</code></td><td>Sim</td><td><code>in</code> verifica <strong>chaves</strong>; <code>get()</code> evita <code>KeyError</code></td><td>Chaves precisam ser imutáveis; <code>1</code> e <code>True</code> colidem</td></tr>
            <tr><td><code>str</code> <code>"abc"</code></td><td>Não</td><td>Todos os métodos devolvem nova string</td><td><code>len("\\n") == 1</code>; <code>"10" &lt; "2"</code> é <code>True</code>; <code>find</code> → <code>-1</code></td></tr>
          </tbody>
        </table>
      </section>

      <section class="cheat-card cheat-wide">
        <h2>Hierarquia de exceções</h2>
        {render_diagram("exceptions")}
      </section>
    </div>

    <section class="traps-explorer" aria-labelledby="titulo-pegadinhas">
      <div class="section-head">
        <h2 id="titulo-pegadinhas">Todas as pegadinhas dos 4 blocos ({len(trap_items)})</h2>
        <div class="filter-bar">
          <div class="filter-buttons" role="group" aria-label="Filtrar pegadinhas por bloco">
            <button type="button" class="chip active" data-trap-filter="all">Todas</button>
            <button type="button" class="chip" data-trap-filter="1">Bloco 1</button>
            <button type="button" class="chip" data-trap-filter="2">Bloco 2</button>
            <button type="button" class="chip" data-trap-filter="3">Bloco 3</button>
            <button type="button" class="chip" data-trap-filter="4">Bloco 4</button>
          </div>
          <label class="sr-only" for="trap-search">Buscar pegadinha</label>
          <input id="trap-search" type="search" placeholder="Buscar palavra-chave (ex.: else, None, slice)...">
        </div>
      </div>
      <ul class="trap-list" id="trap-list">{''.join(trap_items)}</ul>
    </section>
  </main>''',
        active="revisao-rapida",
    )
    return html


def simulado_page(questions: list[dict]) -> str:
    enriched = []
    for q in questions:
        item = dict(q)
        item["promptHtml"] = render_inline_md(q["prompt"])
        item["codeHtml"] = highlight_python(q["code"]) if q.get("code") else ""
        item["optionsHtml"] = [render_inline_md(opt) for opt in q["options"]]
        item["explanationHtml"] = render_inline_md(q["explanation"])
        enriched.append(item)

    interleaved_count = sum(1 for q in questions if q.get("interleaved"))
    html = page(
        "Prática & Simulado PCEP-30-02 | Estudos PCEP",
        "Simulado cronometrado PCEP-30-02 (30 questões em 40 min) e treino direcionado por bloco, interleaving e caderno de erros.",
        f'''
  <main class="shell app-page" id="conteudo" tabindex="-1">
    <header class="lesson-header">
      <div class="lesson-meta">
        <span class="label">Prática ativa · Testing Effect</span>
        <span class="weight-pill">{len(questions)} questões · Simulado 30q / 40 min</span>
      </div>
      <h1>Prática &amp; Simulado PCEP-30-02</h1>
      <p class="intro">Treine execução mental de código sob tempo real, pratique com mistura entre blocos (<em>interleaving</em>) e revise automaticamente o que errar.</p>
    </header>

    <section id="quiz-setup" class="setup-panel" aria-label="Configurar sessão de prática">
      <div class="mode-grid">
        <button type="button" class="mode-card mode-featured" data-start-mode="exam">
          <span class="label">Formato oficial PCEP-30-02</span>
          <h3>Simulado Cronometrado</h3>
          <p>30 questões ponderadas (5 B1 · 9 B2 · 8 B3 · 8 B4), timer de 40 min, nota de corte 70% (21/30) e diagnóstico por bloco.</p>
        </button>
        <button type="button" class="mode-card" data-start-mode="interleaved">
          <span class="label">Prática intercalada (Interleaving)</span>
          <h3>Treino Misto (15 questões)</h3>
          <p>Questões embaralhadas dos 4 blocos com feedback imediato e explicação passo a passo.</p>
        </button>
        <button type="button" class="mode-card" data-start-mode="synthesis">
          <span class="label">Nível prova · Multi-conceito</span>
          <h3>Questões Integradoras ({interleaved_count})</h3>
          <p>Snippets que combinam 2 ou mais blocos (funções + aliasing + loops + exceções).</p>
        </button>
        <button type="button" class="mode-card" data-start-mode="errors" id="btn-errors-mode">
          <span class="label">Revisão orientada a falhas</span>
          <h3>Caderno de Erros (<span id="error-count-badge">0</span>)</h3>
          <p>Pratique apenas as questões que você errou anteriormente até dominar todas.</p>
        </button>
      </div>

      <div class="block-practice-bar">
        <span>Ou treine um bloco específico:</span>
        <div class="filter-buttons">
          <button type="button" class="chip" data-start-block="1">Bloco 1 · Fundamentos (18%)</button>
          <button type="button" class="chip" data-start-block="2">Bloco 2 · Controle de fluxo (29%)</button>
          <button type="button" class="chip" data-start-block="3">Bloco 3 · Coleções (25%)</button>
          <button type="button" class="chip" data-start-block="4">Bloco 4 · Funções e exceções (28%)</button>
        </div>
      </div>
    </section>

    <section id="quiz-stage" class="quiz-stage" hidden aria-live="polite"></section>
    <section id="quiz-results" class="quiz-results" hidden aria-live="polite"></section>

    {safe_json_script("questions-data", enriched)}
  </main>''',
        active="simulado",
    )
    return html


def flashcards_page(flashcards: list[dict]) -> str:
    enriched = []
    for card in flashcards:
        item = dict(card)
        item["frontHtml"] = render_inline_md(card["front"])
        item["backHtml"] = render_inline_md(card["back"])
        enriched.append(item)

    html = page(
        "Flashcards SRS | Estudos PCEP",
        "60 flashcards com repetição espaçada (Leitner) para memorizar precedência, bitwise, exceções e pegadinhas do PCEP-30-02.",
        f'''
  <main class="shell app-page" id="conteudo" tabindex="-1">
    <header class="lesson-header">
      <div class="lesson-meta">
        <span class="label">Repetição Espaçada · Sistema Leitner</span>
        <span class="weight-pill">{len(flashcards)} flashcards</span>
      </div>
      <h1>Flashcards de Memorização</h1>
      <p class="intro">Fixe precedência, regras bitwise, hierarquia de exceções e pegadinhas com intervalos crescentes (1, 3, 7 e 14 dias) salvos localmente.</p>
      <div class="quick-jumps">
        <a class="jump-accent" href="./flashcards-pcep-anki.tsv" download>Baixar deck para Anki (.tsv)</a>
        <a href="./revisao-rapida.html">Abrir revisão rápida</a>
      </div>
    </header>

    <section class="srs-controls" aria-label="Filtros dos flashcards">
      <div class="filter-buttons" role="group" aria-label="Filtrar deck">
        <button type="button" class="chip active" data-srs-filter="due">Vencidos hoje</button>
        <button type="button" class="chip" data-srs-filter="all">Todos ({len(flashcards)})</button>
        <button type="button" class="chip" data-srs-filter="1">Bloco 1</button>
        <button type="button" class="chip" data-srs-filter="2">Bloco 2</button>
        <button type="button" class="chip" data-srs-filter="3">Bloco 3</button>
        <button type="button" class="chip" data-srs-filter="4">Bloco 4</button>
      </div>
      <div class="srs-boxes" id="srs-boxes" aria-label="Distribuição nas caixas Leitner"></div>
    </section>

    <section id="srs-stage" class="srs-stage" aria-live="polite"></section>

    <p class="kbd-hint">Atalhos: <kbd>Espaço</kbd> vira o card · <kbd>1</kbd> Errei · <kbd>2</kbd> Difícil · <kbd>3</kbd> Bom · <kbd>4</kbd> Fácil</p>

    {safe_json_script("flashcards-data", enriched)}
  </main>''',
        active="flashcards",
    )
    return html


def export_anki_tsv(flashcards: list[dict]) -> str:
    lines = [
        "#separator:tab",
        "#html:false",
        "#tags column:3",
    ]
    for card in flashcards:
        front = card["front"].replace("\t", " ").replace("\n", " ")
        back = card["back"].replace("\t", " ").replace("\n", " ")
        tags = f"pcep bloco-{card['block']} {card['tag']}"
        lines.append(f"{front}\t{back}\t{tags}")
    return "\n".join(lines) + "\n"


def main() -> None:
    _configure_markdown_renderers()
    OUTPUT.mkdir(exist_ok=True)

    questions = json.loads((SITE / "data" / "questions.json").read_text(encoding="utf-8"))
    flashcards = json.loads((SITE / "data" / "flashcards.json").read_text(encoding="utf-8"))

    shutil.copyfile(SITE / "styles.css", OUTPUT / "styles.css")
    shutil.copyfile(SITE / "app.js", OUTPUT / "app.js")

    checklist_totals: dict[int, int] = {}
    for index, block in enumerate(BLOCKS):
        page_html, count = block_page(index, questions)
        checklist_totals[block.number] = count
        (OUTPUT / f"{block.slug}.html").write_text(page_html, encoding="utf-8")

    (OUTPUT / "index.html").write_text(home(questions, flashcards, checklist_totals), encoding="utf-8")
    (OUTPUT / "revisao-rapida.html").write_text(cheatsheet_page(), encoding="utf-8")
    (OUTPUT / "simulado.html").write_text(simulado_page(questions), encoding="utf-8")
    (OUTPUT / "flashcards.html").write_text(flashcards_page(flashcards), encoding="utf-8")
    (OUTPUT / "flashcards-pcep-anki.tsv").write_text(export_anki_tsv(flashcards), encoding="utf-8")


if __name__ == "__main__":
    main()
