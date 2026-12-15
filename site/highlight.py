"""Build-time Python syntax highlighter using only the standard library."""

from html import escape
import io
import keyword
import re
import tokenize


BUILTINS = frozenset({
    "abs", "all", "any", "bin", "bool", "chr", "dict", "enumerate", "float",
    "hex", "id", "input", "int", "isinstance", "len", "list", "max", "min",
    "next", "oct", "ord", "pow", "print", "range", "round", "set", "sorted",
    "str", "sum", "tuple", "type",
    "BaseException", "Exception", "SystemExit", "KeyboardInterrupt",
    "ArithmeticError", "ZeroDivisionError", "LookupError", "IndexError",
    "KeyError", "TypeError", "ValueError", "NameError", "AttributeError",
    "SyntaxError", "IndentationError", "RuntimeError", "RecursionError",
    "UnboundLocalError", "StopIteration",
})

FALLBACK_PATTERN = re.compile(
    r"(?P<comment>#[^\n]*)"
    r"|(?P<string>\"\"\"[\s\S]*?\"\"\"|'''[\s\S]*?'''|\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*')"
    r"|(?P<number>\b0[bBoOxX][0-9a-fA-F_]+\b|\b\d[\d_]*(?:\.[\d_]*)?(?:[eE][+-]?\d+)?\b|\.\d[\d_]*\b)"
    r"|(?P<ident>\b[A-Za-z_][A-Za-z0-9_]*\b)"
)


def _wrap(cls: str, text: str) -> str:
    return f'<span class="tok-{cls}">{escape(text)}</span>'


def _classify_name(name: str) -> str | None:
    if name in ("True", "False", "None"):
        return "const"
    if keyword.iskeyword(name):
        return "kw"
    if name in BUILTINS:
        return "bi"
    return None


def _fallback_highlight(source: str) -> str:
    """Regex highlighter for intentionally invalid Python syntax snippets."""
    parts = []
    pos = 0
    for match in FALLBACK_PATTERN.finditer(source):
        start, end = match.span()
        if start > pos:
            parts.append(escape(source[pos:start]))
        kind = match.lastgroup
        text = match.group()
        if kind == "comment":
            parts.append(_wrap("cm", text))
        elif kind == "string":
            parts.append(_wrap("st", text))
        elif kind == "number":
            parts.append(_wrap("nu", text))
        elif kind == "ident":
            cls = _classify_name(text)
            parts.append(_wrap(cls, text) if cls else escape(text))
        pos = end
    if pos < len(source):
        parts.append(escape(source[pos:]))
    return "".join(parts)


def highlight_python(source: str) -> str:
    """Return syntax-highlighted HTML for Python source code."""
    lines = source.splitlines(keepends=True)
    if not lines:
        return ""

    offsets = [0]
    for line in lines:
        offsets.append(offsets[-1] + len(line))

    def to_offset(pos: tuple[int, int]) -> int:
        row, col = pos
        if row - 1 >= len(offsets):
            return len(source)
        return offsets[row - 1] + col

    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (tokenize.TokenError, IndentationError):
        return _fallback_highlight(source)

    parts: list[str] = []
    cursor = 0
    prev_kw = ""

    for tok in tokens:
        if tok.type in (
            tokenize.ENCODING, tokenize.ENDMARKER, tokenize.INDENT,
            tokenize.DEDENT, tokenize.NEWLINE, tokenize.NL,
        ):
            continue
        start = to_offset(tok.start)
        end = to_offset(tok.end)
        if start < cursor or end <= start:
            continue
        if start > cursor:
            parts.append(escape(source[cursor:start]))

        text = source[start:end]
        cls: str | None = None
        if tok.type == tokenize.COMMENT:
            cls = "cm"
        elif tok.type == tokenize.STRING or getattr(tokenize, "FSTRING_START", -1) in (tok.type,) or getattr(tokenize, "FSTRING_MIDDLE", -1) == tok.type or getattr(tokenize, "FSTRING_END", -1) == tok.type:
            cls = "st"
        elif tok.type == tokenize.NUMBER:
            cls = "nu"
        elif tok.type == tokenize.NAME:
            if prev_kw == "def":
                cls = "fn"
            else:
                cls = _classify_name(text)
            prev_kw = text if text == "def" else ""
        elif tok.type == tokenize.OP:
            cls = "op"
            prev_kw = ""
        else:
            prev_kw = ""

        parts.append(_wrap(cls, text) if cls else escape(text))
        cursor = end

    if cursor < len(source):
        parts.append(escape(source[cursor:]))
    return "".join(parts)
