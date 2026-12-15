import re
import shutil
from dataclasses import dataclass
from html import escape
from pathlib import Path
from unicodedata import normalize

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dist"
MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable("table")


@dataclass(frozen=True)
class Block:
    slug: str
    title: str
    description: str


BLOCKS = (
    Block("bloco-1-fundamentos", "Fundamentos de Python",
          "Da estrutura de um programa aos tipos, operadores e à entrada e saída no console."),
    Block("bloco-2-controle-de-fluxo", "Controle de fluxo",
          "Tome decisões com if e pratique laços, range(), break, continue e pass."),
    Block("bloco-3-colecoes", "Coleções de dados",
          "Trabalhe com listas, tuplas, dicionários e strings."),
    Block("bloco-4-funcoes-e-excecoes", "Funções e exceções",
          "Estude parâmetros, retorno, escopo e tratamento de exceções."),
)


def page(title, description, content):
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
      <a href="./index.html#blocos">Blocos de estudo</a>
    </div>
  </header>
  {content}
  <footer class="shell footer">Guia de estudos para a certificação PCEP</footer>
</body>
</html>
'''


def home():
    cards = "\n".join(
        f'''<li><a class="block-card" href="./{block.slug}.html">
          <span class="label">Bloco {number}</span>
          <h3>{escape(block.title)}</h3>
          <p>{escape(block.description)}</p>
        </a></li>'''
        for number, block in enumerate(BLOCKS, start=1)
    )
    description = "Estude os quatro blocos da PCEP com exemplos em Python e perguntas de revisão."
    return page("Estudos PCEP | Guia de estudos", description, f'''
  <main class="shell home" id="conteudo" tabindex="-1">
    <section class="hero">
      <div>
        <p class="label">Certificação de Python</p>
        <h1>Guia de estudos para a PCEP</h1>
        <p class="intro">Aprenda os fundamentos, pratique com exemplos em Python e teste sua compreensão com perguntas de revisão.</p>
        <a class="button" href="./{BLOCKS[0].slug}.html">Começar pelo bloco 1</a>
      </div>
      <div class="practice">
        <p class="label">Exercício de revisão</p>
        <p>Qual é a saída deste código?</p>
        <pre><code>print(2 ** 3 ** 2)</code></pre>
        <a href="./{BLOCKS[0].slug}.html#perguntas-de-revisao">Conferir no bloco 1</a>
      </div>
    </section>
    <section class="blocks" id="blocos" aria-labelledby="titulo-blocos">
      <h2 id="titulo-blocos">Blocos de estudo</h2>
      <ol class="block-grid">{cards}</ol>
    </section>
  </main>''')


def render_markdown(source):
    tokens = MARKDOWN.parse(source)
    if tokens and tokens[0].type == "heading_open" and tokens[0].tag == "h1":
        tokens = tokens[3:]

    links = []
    anchors = set()
    for index, token in enumerate(tokens):
        if token.type != "heading_open" or token.tag != "h2":
            continue
        heading = tokens[index + 1]
        ascii_text = normalize("NFKD", heading.content).encode("ascii", "ignore").decode("ascii")
        slug = re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-") or "secao"
        anchor = slug
        suffix = 2
        while anchor in anchors:
            anchor = f"{slug}-{suffix}"
            suffix += 1
        anchors.add(anchor)
        token.attrSet("id", anchor)
        label = MARKDOWN.renderer.renderInline(heading.children, MARKDOWN.options, {})
        links.append(f'<li><a href="#{anchor}">{label}</a></li>')

    return MARKDOWN.renderer.render(tokens, MARKDOWN.options, {}), "\n".join(links)


def block_page(index):
    block = BLOCKS[index]
    source = (ROOT / f"{block.slug}.md").read_text(encoding="utf-8")
    article, sections = render_markdown(source)
    block_links = []
    for number, entry in enumerate(BLOCKS, start=1):
        current = ' aria-current="page"' if entry == block else ""
        block_links.append(f'<li><a href="./{entry.slug}.html"{current}>{number}. {escape(entry.title)}</a></li>')

    previous = ""
    if index > 0:
        previous = f'<a href="./{BLOCKS[index - 1].slug}.html" rel="prev">Bloco anterior</a>'
    next_link = '<a href="./index.html#blocos">Voltar aos blocos</a>'
    if index + 1 < len(BLOCKS):
        next_link = f'<a href="./{BLOCKS[index + 1].slug}.html" rel="next">Próximo bloco</a>'

    return page(f"{block.title} | Estudos PCEP", block.description, f'''
  <main class="shell lesson" id="conteudo" tabindex="-1">
    <header class="lesson-header">
      <p class="label">Bloco {index + 1} de {len(BLOCKS)}</p>
      <h1>{escape(block.title)}</h1>
      <p class="intro">{escape(block.description)}</p>
    </header>
    <div class="lesson-layout">
      <aside class="sidebar">
        <nav aria-label="Sumário do bloco">
          <p>Sumário</p>
          <ul>{sections}</ul>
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
  </main>''')


def main():
    OUTPUT.mkdir(exist_ok=True)
    shutil.copyfile(ROOT / "site" / "styles.css", OUTPUT / "styles.css")
    (OUTPUT / "index.html").write_text(home(), encoding="utf-8")
    for index, block in enumerate(BLOCKS):
        (OUTPUT / f"{block.slug}.html").write_text(block_page(index), encoding="utf-8")


if __name__ == "__main__":
    main()
