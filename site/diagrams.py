"""Inline SVG mental-model diagrams for PCEP-30-02 study blocks."""

DIAGRAMS: dict[str, tuple[str, str]] = {
    "loop-else": (
        "Fluxo de decisão de for-else e while-else em Python: o else executa em qualquer término sem break, inclusive com zero iterações.",
        '''<svg viewBox="0 0 680 260" role="img" aria-labelledby="diag-loop-else-title" xmlns="http://www.w3.org/2000/svg">
  <title id="diag-loop-else-title">Fluxo de execução de while-else e for-else</title>
  <defs>
    <marker id="arr-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9Z" fill="#14604f"/>
    </marker>
    <marker id="arr-w" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9Z" fill="#a65112"/>
    </marker>
  </defs>
  <rect x="14" y="92" width="150" height="58" rx="10" fill="#e9f1ec" stroke="#14604f" stroke-width="2"/>
  <text x="89" y="116" text-anchor="middle" font-size="13" font-weight="700" fill="#152b28">Condição / Próximo</text>
  <text x="89" y="135" text-anchor="middle" font-size="11.5" fill="#4c605b">while cond / for x in it</text>

  <rect x="236" y="24" width="142" height="54" rx="10" fill="#ffffff" stroke="#14604f" stroke-width="2"/>
  <text x="307" y="47" text-anchor="middle" font-size="13" font-weight="700" fill="#152b28">Corpo do loop</text>
  <text x="307" y="65" text-anchor="middle" font-size="11.5" fill="#4c605b">continue volta ao topo</text>

  <rect x="448" y="24" width="110" height="54" rx="10" fill="#fff8ef" stroke="#a65112" stroke-width="2"/>
  <text x="503" y="47" text-anchor="middle" font-size="13" font-weight="700" fill="#a65112">break?</text>
  <text x="503" y="65" text-anchor="middle" font-size="11" fill="#7c3e0d">interrupção</text>

  <rect x="236" y="168" width="192" height="62" rx="10" fill="#142c29" stroke="#14604f" stroke-width="2"/>
  <text x="332" y="194" text-anchor="middle" font-size="13" font-weight="700" fill="#e7f3ec">Bloco else: EXECUTA</text>
  <text x="332" y="214" text-anchor="middle" font-size="11" fill="#b3e3ce">inclusive se rodou 0 vezes!</text>

  <rect x="520" y="168" width="144" height="62" rx="10" fill="#f7f8f5" stroke="#4c605b" stroke-width="2"/>
  <text x="592" y="194" text-anchor="middle" font-size="13" font-weight="700" fill="#152b28">Após o loop</text>
  <text x="592" y="214" text-anchor="middle" font-size="11" fill="#4c605b">próxima instrução</text>

  <!-- True / has item -->
  <path d="M164 106 L200 106 L200 51 L234 51" fill="none" stroke="#14604f" stroke-width="2" marker-end="url(#arr-g)"/>
  <text x="196" y="43" text-anchor="end" font-size="11.5" font-weight="700" fill="#14604f">Sim</text>

  <!-- Body to break check -->
  <path d="M378 51 L446 51" fill="none" stroke="#14604f" stroke-width="2" marker-end="url(#arr-g)"/>

  <!-- No break: loop back -->
  <path d="M503 78 L503 118 L166 118" fill="none" stroke="#14604f" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#arr-g)"/>
  <text x="360" y="111" text-anchor="middle" font-size="11" fill="#14604f">Não houve break → próxima iteração</text>

  <!-- Break -> skip else -->
  <path d="M558 51 L602 51 L602 166" fill="none" stroke="#a65112" stroke-width="2.2" marker-end="url(#arr-w)"/>
  <text x="612" y="112" text-anchor="start" font-size="11.5" font-weight="700" fill="#a65112">Sim</text>
  <text x="612" y="128" text-anchor="start" font-size="10.5" fill="#a65112">(pula else!)</text>

  <!-- False / exhausted -> else -->
  <path d="M89 150 L89 199 L234 199" fill="none" stroke="#14604f" stroke-width="2.2" marker-end="url(#arr-g)"/>
  <text x="102" y="190" font-size="11.5" font-weight="700" fill="#14604f">Fim normal (ou 0x)</text>

  <!-- Else -> after -->
  <path d="M428 199 L518 199" fill="none" stroke="#14604f" stroke-width="2" marker-end="url(#arr-g)"/>
</svg>'''
    ),
    "aliasing": (
        "Modelo de memória comparando alias (b = a, ambos apontam para a mesma lista) e cópia rasa (b = a[:], cria nova lista externa).",
        '''<svg viewBox="0 0 680 215" role="img" aria-labelledby="diag-aliasing-title" xmlns="http://www.w3.org/2000/svg">
  <title id="diag-aliasing-title">Comparação entre alias e cópia rasa de lista</title>
  <defs>
    <marker id="al-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9Z" fill="#14604f"/>
    </marker>
    <marker id="al-w" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9Z" fill="#a65112"/>
    </marker>
  </defs>
  <!-- Left panel: Alias -->
  <rect x="10" y="10" width="320" height="195" rx="12" fill="#fff8ef" stroke="#e5c8a8" stroke-width="1.5"/>
  <text x="26" y="36" font-size="13.5" font-weight="700" fill="#a65112">Alias: b = a (mesmo objeto)</text>

  <rect x="30" y="62" width="54" height="34" rx="6" fill="#ffffff" stroke="#a65112" stroke-width="1.8"/>
  <text x="57" y="84" text-anchor="middle" font-family="ui-monospace, monospace" font-size="14" font-weight="700" fill="#152b28">a</text>

  <rect x="30" y="132" width="54" height="34" rx="6" fill="#ffffff" stroke="#a65112" stroke-width="1.8"/>
  <text x="57" y="154" text-anchor="middle" font-family="ui-monospace, monospace" font-size="14" font-weight="700" fill="#152b28">b</text>

  <rect x="164" y="88" width="144" height="52" rx="8" fill="#142c29"/>
  <text x="236" y="112" text-anchor="middle" font-family="ui-monospace, monospace" font-size="14" font-weight="700" fill="#e7f3ec">[1, 2, 3, 4]</text>
  <text x="236" y="130" text-anchor="middle" font-size="10.5" fill="#b3e3ce">b.append(4) altera a!</text>

  <path d="M84 79 L160 106" fill="none" stroke="#a65112" stroke-width="2" marker-end="url(#al-w)"/>
  <path d="M84 149 L160 122" fill="none" stroke="#a65112" stroke-width="2" marker-end="url(#al-w)"/>
  <text x="170" y="188" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11.5" fill="#7c3e0d">a is b → True</text>

  <!-- Right panel: Shallow copy -->
  <rect x="350" y="10" width="320" height="195" rx="12" fill="#e9f1ec" stroke="#b9d1c5" stroke-width="1.5"/>
  <text x="366" y="36" font-size="13.5" font-weight="700" fill="#14604f">Cópia rasa: b = a[:] / a.copy()</text>

  <rect x="370" y="62" width="54" height="34" rx="6" fill="#ffffff" stroke="#14604f" stroke-width="1.8"/>
  <text x="397" y="84" text-anchor="middle" font-family="ui-monospace, monospace" font-size="14" font-weight="700" fill="#152b28">a</text>

  <rect x="370" y="132" width="54" height="34" rx="6" fill="#ffffff" stroke="#14604f" stroke-width="1.8"/>
  <text x="397" y="154" text-anchor="middle" font-family="ui-monospace, monospace" font-size="14" font-weight="700" fill="#152b28">b</text>

  <rect x="504" y="56" width="144" height="44" rx="8" fill="#142c29"/>
  <text x="576" y="83" text-anchor="middle" font-family="ui-monospace, monospace" font-size="14" font-weight="700" fill="#e7f3ec">[1, 2, 3]</text>

  <rect x="504" y="126" width="144" height="44" rx="8" fill="#142c29"/>
  <text x="576" y="153" text-anchor="middle" font-family="ui-monospace, monospace" font-size="14" font-weight="700" fill="#b3e3ce">[1, 2, 3, 4]</text>

  <path d="M424 79 L500 79" fill="none" stroke="#14604f" stroke-width="2" marker-end="url(#al-g)"/>
  <path d="M424 149 L500 149" fill="none" stroke="#14604f" stroke-width="2" marker-end="url(#al-g)"/>
  <text x="510" y="191" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11.5" fill="#14604f">a is b → False</text>
</svg>'''
    ),
    "matrix-alias": (
        "Por que [[0] * 3] * 2 altera todas as linhas ao mesmo tempo versus list comprehension com listas independentes.",
        '''<svg viewBox="0 0 680 220" role="img" aria-labelledby="diag-matrix-title" xmlns="http://www.w3.org/2000/svg">
  <title id="diag-matrix-title">Linhas compartilhadas em [[0] * 3] * 2 versus linhas independentes</title>
  <defs>
    <marker id="mx-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9Z" fill="#14604f"/>
    </marker>
    <marker id="mx-w" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9Z" fill="#a65112"/>
    </marker>
  </defs>
  <!-- Left: Bug -->
  <rect x="10" y="10" width="320" height="200" rx="12" fill="#fff8ef" stroke="#e5c8a8" stroke-width="1.5"/>
  <text x="24" y="35" font-size="13" font-weight="700" fill="#a65112">Armadilha: m = [[0] * 3] * 2</text>

  <rect x="26" y="64" width="90" height="36" rx="6" fill="#ffffff" stroke="#a65112" stroke-width="1.6"/>
  <text x="71" y="87" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13" fill="#152b28">m[0]</text>
  <rect x="26" y="114" width="90" height="36" rx="6" fill="#ffffff" stroke="#a65112" stroke-width="1.6"/>
  <text x="71" y="137" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13" fill="#152b28">m[1]</text>

  <rect x="180" y="84" width="132" height="50" rx="8" fill="#142c29"/>
  <text x="246" y="114" text-anchor="middle" font-family="ui-monospace, monospace" font-size="14" font-weight="700" fill="#ffd8b0">[0, 9, 0]</text>

  <path d="M116 82 L176 104" fill="none" stroke="#a65112" stroke-width="2" marker-end="url(#mx-w)"/>
  <path d="M116 132 L176 114" fill="none" stroke="#a65112" stroke-width="2" marker-end="url(#mx-w)"/>
  <text x="170" y="182" text-anchor="middle" font-size="11.5" fill="#7c3e0d">m[0] is m[1] → True (mesma linha!)</text>

  <!-- Right: Safe -->
  <rect x="350" y="10" width="320" height="200" rx="12" fill="#e9f1ec" stroke="#b9d1c5" stroke-width="1.5"/>
  <text x="364" y="35" font-size="13" font-weight="700" fill="#14604f">Seguro: [[0]*3 for _ in range(2)]</text>

  <rect x="366" y="64" width="90" height="36" rx="6" fill="#ffffff" stroke="#14604f" stroke-width="1.6"/>
  <text x="411" y="87" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13" fill="#152b28">m[0]</text>
  <rect x="366" y="122" width="90" height="36" rx="6" fill="#ffffff" stroke="#14604f" stroke-width="1.6"/>
  <text x="411" y="145" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13" fill="#152b28">m[1]</text>

  <rect x="520" y="60" width="132" height="44" rx="8" fill="#142c29"/>
  <text x="586" y="87" text-anchor="middle" font-family="ui-monospace, monospace" font-size="14" font-weight="700" fill="#b3e3ce">[0, 9, 0]</text>

  <rect x="520" y="118" width="132" height="44" rx="8" fill="#142c29"/>
  <text x="586" y="145" text-anchor="middle" font-family="ui-monospace, monospace" font-size="14" font-weight="700" fill="#e7f3ec">[0, 0, 0]</text>

  <path d="M456 82 L516 82" fill="none" stroke="#14604f" stroke-width="2" marker-end="url(#mx-g)"/>
  <path d="M456 140 L516 140" fill="none" stroke="#14604f" stroke-width="2" marker-end="url(#mx-g)"/>
  <text x="510" y="190" text-anchor="middle" font-size="11.5" fill="#14604f">m[0] is m[1] → False (independentes)</text>
</svg>'''
    ),
    "scope-mutable": (
        "Diferença entre mutar um parâmetro mutável (lst.append afeta o chamador) e reatribuir o parâmetro local (lst = [0, 0] não afeta o chamador).",
        '''<svg viewBox="0 0 680 225" role="img" aria-labelledby="diag-scope-title" xmlns="http://www.w3.org/2000/svg">
  <title id="diag-scope-title">Mutação in-place versus reatribuição de parâmetro em função</title>
  <defs>
    <marker id="sc-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9Z" fill="#14604f"/>
    </marker>
    <marker id="sc-w" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9Z" fill="#a65112"/>
    </marker>
  </defs>
  <!-- Left: Mutate -->
  <rect x="10" y="10" width="320" height="205" rx="12" fill="#fff8ef" stroke="#e5c8a8" stroke-width="1.5"/>
  <text x="24" y="34" font-size="13" font-weight="700" fill="#a65112">1. Mutação: lst.append(99)</text>

  <rect x="26" y="56" width="106" height="38" rx="6" fill="#ffffff" stroke="#4c605b" stroke-width="1.5"/>
  <text x="79" y="72" text-anchor="middle" font-size="10.5" fill="#4c605b">Global</text>
  <text x="79" y="88" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13" font-weight="700" fill="#152b28">nums</text>

  <rect x="26" y="124" width="106" height="38" rx="6" fill="#ffffff" stroke="#a65112" stroke-width="1.8"/>
  <text x="79" y="140" text-anchor="middle" font-size="10.5" fill="#a65112">Local (função)</text>
  <text x="79" y="156" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13" font-weight="700" fill="#152b28">lst</text>

  <rect x="184" y="84" width="132" height="52" rx="8" fill="#142c29"/>
  <text x="250" y="108" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13.5" font-weight="700" fill="#ffd8b0">[1, 2, 99]</text>
  <text x="250" y="126" text-anchor="middle" font-size="10.5" fill="#b3e3ce">alterado in-place</text>

  <path d="M132 75 L180 102" fill="none" stroke="#4c605b" stroke-width="1.8" marker-end="url(#sc-g)"/>
  <path d="M132 143 L180 118" fill="none" stroke="#a65112" stroke-width="2" marker-end="url(#sc-w)"/>
  <text x="170" y="196" text-anchor="middle" font-size="11.5" fill="#7c3e0d">Fora da função: nums == [1, 2, 99]</text>

  <!-- Right: Rebind -->
  <rect x="350" y="10" width="320" height="205" rx="12" fill="#e9f1ec" stroke="#b9d1c5" stroke-width="1.5"/>
  <text x="364" y="34" font-size="13" font-weight="700" fill="#14604f">2. Reatribuição: lst = [0, 0]</text>

  <rect x="366" y="56" width="106" height="38" rx="6" fill="#ffffff" stroke="#14604f" stroke-width="1.5"/>
  <text x="419" y="72" text-anchor="middle" font-size="10.5" fill="#4c605b">Global</text>
  <text x="419" y="88" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13" font-weight="700" fill="#152b28">nums</text>

  <rect x="366" y="124" width="106" height="38" rx="6" fill="#ffffff" stroke="#14604f" stroke-width="1.8"/>
  <text x="419" y="140" text-anchor="middle" font-size="10.5" fill="#14604f">Local (função)</text>
  <text x="419" y="156" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13" font-weight="700" fill="#152b28">lst</text>

  <rect x="524" y="54" width="132" height="42" rx="8" fill="#142c29"/>
  <text x="590" y="80" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13.5" font-weight="700" fill="#e7f3ec">[1, 2, 99]</text>

  <rect x="524" y="122" width="132" height="42" rx="8" fill="#203c37"/>
  <text x="590" y="148" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13.5" font-weight="700" fill="#b3e3ce">[0, 0]</text>

  <path d="M472 75 L520 75" fill="none" stroke="#14604f" stroke-width="2" marker-end="url(#sc-g)"/>
  <path d="M472 143 L520 143" fill="none" stroke="#14604f" stroke-width="2" marker-end="url(#sc-g)"/>
  <text x="510" y="196" text-anchor="middle" font-size="11.5" fill="#14604f">Fora da função: nums segue intacto!</text>
</svg>'''
    ),
    "exceptions": (
        "Hierarquia de exceções embutidas cobradas no PCEP-30-02, destacando o que except Exception captura e o que escapa.",
        '''<svg viewBox="0 0 680 310" role="img" aria-labelledby="diag-exc-title" xmlns="http://www.w3.org/2000/svg">
  <title id="diag-exc-title">Hierarquia de exceções embutidas do PCEP-30-02</title>
  <!-- BaseException -->
  <rect x="255" y="10" width="170" height="36" rx="8" fill="#142c29"/>
  <text x="340" y="33" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13.5" font-weight="700" fill="#e7f3ec">BaseException</text>

  <!-- Branches from BaseException -->
  <path d="M340 46 L340 64 M100 64 L540 64 M100 64 L100 84 M255 64 L255 84 M540 64 L540 84" fill="none" stroke="#4c605b" stroke-width="1.8"/>

  <!-- Outside Exception -->
  <rect x="26" y="84" width="148" height="34" rx="7" fill="#fff8ef" stroke="#a65112" stroke-width="1.8"/>
  <text x="100" y="106" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12.5" font-weight="700" fill="#a65112">SystemExit</text>

  <rect x="184" y="84" width="154" height="34" rx="7" fill="#fff8ef" stroke="#a65112" stroke-width="1.8"/>
  <text x="261" y="106" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="#a65112">KeyboardInterrupt</text>

  <text x="180" y="136" text-anchor="middle" font-size="10.5" font-weight="600" fill="#a65112">NÃO capturadas por except Exception</text>

  <!-- Exception group box -->
  <rect x="18" y="152" width="644" height="148" rx="12" fill="#e9f1ec" stroke="#14604f" stroke-width="1.8" stroke-dasharray="6 4"/>
  <rect x="468" y="84" width="144" height="34" rx="7" fill="#14604f"/>
  <text x="540" y="106" text-anchor="middle" font-family="ui-monospace, monospace" font-size="13" font-weight="700" fill="#ffffff">Exception</text>
  <path d="M540 118 L540 152" fill="none" stroke="#14604f" stroke-width="2"/>
  <text x="34" y="172" font-size="11" font-weight="700" fill="#14604f">Capturadas por except Exception:</text>

  <!-- ArithmeticError -> ZeroDivisionError -->
  <rect x="34" y="186" width="148" height="32" rx="6" fill="#ffffff" stroke="#14604f" stroke-width="1.6"/>
  <text x="108" y="207" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="#152b28">ArithmeticError</text>
  <path d="M108 218 L108 248" fill="none" stroke="#14604f" stroke-width="1.6"/>
  <rect x="34" y="248" width="148" height="32" rx="6" fill="#142c29"/>
  <text x="108" y="269" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11.5" fill="#e7f3ec">ZeroDivisionError</text>

  <!-- LookupError -> IndexError, KeyError -->
  <rect x="206" y="186" width="166" height="32" rx="6" fill="#ffffff" stroke="#14604f" stroke-width="1.6"/>
  <text x="289" y="207" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="#152b28">LookupError</text>
  <path d="M289 218 L289 233 M246 233 L332 233 M246 233 L246 248 M332 233 L332 248" fill="none" stroke="#14604f" stroke-width="1.6"/>
  <rect x="196" y="248" width="94" height="32" rx="6" fill="#142c29"/>
  <text x="243" y="269" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11.5" fill="#e7f3ec">IndexError</text>
  <rect x="296" y="248" width="84" height="32" rx="6" fill="#142c29"/>
  <text x="338" y="269" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11.5" fill="#e7f3ec">KeyError</text>

  <!-- Direct Exception children -->
  <rect x="404" y="186" width="114" height="32" rx="6" fill="#142c29"/>
  <text x="461" y="207" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11.5" fill="#e7f3ec">TypeError</text>
  <rect x="530" y="186" width="116" height="32" rx="6" fill="#142c29"/>
  <text x="588" y="207" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11.5" fill="#e7f3ec">ValueError</text>

  <rect x="404" y="226" width="114" height="28" rx="6" fill="#ffffff" stroke="#4c605b" stroke-width="1.4"/>
  <text x="461" y="245" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="#152b28">NameError</text>
  <rect x="530" y="226" width="116" height="28" rx="6" fill="#ffffff" stroke="#4c605b" stroke-width="1.4"/>
  <text x="588" y="245" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="#152b28">AttributeError</text>

  <rect x="404" y="262" width="114" height="28" rx="6" fill="#ffffff" stroke="#4c605b" stroke-width="1.4"/>
  <text x="461" y="281" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="#152b28">SyntaxError</text>
  <rect x="530" y="262" width="116" height="28" rx="6" fill="#ffffff" stroke="#4c605b" stroke-width="1.4"/>
  <text x="588" y="281" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10.5" fill="#152b28">RecursionError</text>
</svg>'''
    ),
}


def render_diagram(name: str) -> str:
    key = name.strip()
    if key not in DIAGRAMS:
        return f'<pre><code>[Diagrama desconhecido: {key}]</code></pre>'
    caption, svg = DIAGRAMS[key]
    return f'<figure class="diagram">{svg}<figcaption>{caption}</figcaption></figure>'
