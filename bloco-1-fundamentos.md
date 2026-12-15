# Bloco 1 - Computer Programming and Python Fundamentals

## Escopo do bloco

Este bloco cobre os fundamentos da linguagem e o modelo mental mínimo para não errar questões "simples" por detalhes semânticos. Para alguém pleno, pense neste bloco como uma revisão de runtime, sintaxe, tipos primitivos, operadores e I/O básico do Python. **Peso no exame PCEP-30-02: 18% (~5–6 de 30 questões).**

Objetivos cobertos:

- PCEP-30-02 1.1 - Fundamental terms and definitions
- PCEP-30-02 1.2 - Python's logic and structure
- PCEP-30-02 1.3 - Literals and variables
- PCEP-30-02 1.4 - Operators and data types
- PCEP-30-02 1.5 - Console input/output

## 1.1 Interpretador, compilador, lexis, syntax e semantics

### Interpreting e interpreter

Em alto nível, dizemos que Python é uma linguagem interpretada: você escreve código-fonte e um interpretador executa esse código.

No entanto, a resposta tecnicamente mais correta para CPython é:

1. O código-fonte `.py` é analisado.
2. Ele é compilado para bytecode.
3. A Python Virtual Machine executa esse bytecode.

Para prova, a distinção mais importante é:

- `interpretador` executa instruções da linguagem em tempo de execução;
- `compilador` traduz código-fonte para outra forma executável antes da execução final.

Exemplo conceitual:

- C costuma ser apresentado como "compilado para código de máquina".
- Python costuma ser apresentado como "interpretado".

### Compilation e compiler

Compilar significa traduzir o programa para outra representação. Em linguagens compiladas clássicas, isso normalmente produz um artefato executável. Em Python, existe compilação para bytecode, mas isso não muda o fato de que, no ensino introdutório, o foco é no papel do interpretador.

### Lexis

`Lexis` trata da camada léxica da linguagem: como o código é quebrado em unidades menores chamadas tokens.

Exemplo:

```python
x = 10 + 20
```

Os tokens relevantes incluem:

- `x`
- `=`
- `10`
- `+`
- `20`

### Syntax

`Syntax` trata da forma correta do código. Ela responde: "esta sequência de tokens forma uma instrução válida?"

Exemplo sintaticamente correto:

```python
if x > 0:
    print("positivo")
```

Exemplo com erro de sintaxe:

```python
if x > 0
    print("positivo")
```

Falta `:` após a condição.

### Semantics

`Semantics` trata do significado do código. Um programa pode estar sintaticamente correto e ainda assim fazer a coisa errada.

Exemplo:

```python
radius = 10
area = 2 * 3.14 * radius
```

Isso é sintaticamente válido, mas semanticamente errado se a intenção era calcular área do círculo. A fórmula usada é de circunferência, não de área.

## 1.2 Lógica e estrutura do Python

### Keywords

`Keywords` são palavras reservadas com significado fixo na linguagem. Você não pode usá-las como nomes de variáveis, funções ou outros identificadores.

Exemplos:

- `if`
- `else`
- `for`
- `while`
- `def`
- `return`
- `try`
- `except`
- `True`
- `False`
- `None`

Observações importantes para prova:

- a lista acima é ilustrativa, não exaustiva;
- `print` e `input` são funções embutidas, não keywords;
- `in`, `is`, `and`, `or` e `not` são keywords e costumam aparecer em pegadinhas.

Erro clássico:

```python
for = 10
```

Isso é inválido porque `for` é palavra reservada.

### Instructions

Uma `instruction` é uma instrução executável da linguagem. Em Python introdutório, normalmente pensamos em cada linha executável como uma instrução.

Exemplos:

```python
x = 10
y = x + 1
print(y)
```

Mais de uma instrução pode aparecer em sequência, e o interpretador as executa na ordem do fluxo, salvo quando alguma estrutura de controle muda esse caminho.

### Indentation

Python usa indentação para definir blocos. Isso não é estética; é sintaxe.

Exemplo:

```python
if x > 0:
    print("positivo")
    print("ainda dentro do bloco")
print("fora do bloco")
```

Regras práticas:

- blocos após `if`, `elif`, `else`, `while`, `for`, `def`, `try`, `except` precisam de indentação;
- o padrão recomendado é 4 espaços por nível;
- misturar tabs e spaces é uma fonte clássica de erro.

### Comments

Comentários de uma linha começam com `#`.

```python
# isto é um comentário
x = 10  # comentário ao fim da linha
```

Comentários:

- não são executados;
- servem para explicar intenção;
- não substituem nomes bons e código claro.

## 1.3 Literais, variáveis e sistemas numéricos

### Literais

Um `literal` é um valor escrito diretamente no código.

Exemplos:

```python
42
3.14
True
False
"Python"
'PCEP'
```

### Tipos básicos cobrados aqui

#### Boolean

Valores booleanos em Python:

- `True`
- `False`

Importante:

- começam com letra maiúscula (`true` e `false` geram `NameError`);
- `bool` é **subclasse de `int`**: `True == 1` e `False == 0`.

```python
True == 1       # True
False == 0      # True
True + True     # 2
True * 10       # 10
```

> **Pegadinha:** `1 == True` é `True` e `0 == False` é `True`, mas `type(True)` é `bool` (não `int`) e `1 is True` é `False`.

#### Truthiness e falsiness (`bool()`)

Em contextos lógicos (`if`, `while`, `not`, `bool()`), qualquer valor em Python é avaliado como verdadeiro (*truthy*) ou falso (*falsy*):

| Valores **falsy** (`bool(x) == False`) | Valores **truthy** (`bool(x) == True`) |
|---|---|
| `False`, `None` | `True` |
| `0`, `0.0` | Qualquer número diferente de zero (`-1`, `0.1`) |
| `""` (string vazia) | Qualquer string não vazia — **inclusive `"0"`, `" "` e `"False"`** |
| `[]`, `()`, `{}` (coleções vazias) | Coleções com pelo menos 1 item — **inclusive `[0]` e `[False]`** |

> **Pegadinha:** `bool("False")` é `True` porque `"False"` é uma string não vazia de 5 caracteres.

#### `None`

`None` é um literal especial (e keyword) que representa ausência de valor. Seu tipo é `NoneType`.

```python
result = None
result is None   # True
```

#### Integers

Inteiros não têm parte decimal e aceitam `_` como separador visual de milhares:

```python
0
7
-15
1_000_000   # equivale a 1000000
```

#### Floating-point numbers

Floats representam números com ponto decimal. O zero antes ou depois do ponto pode ser omitido:

```python
3.14
-0.5
2.0
.5          # 0.5
5.          # 5.0
```

Em Python, o separador decimal é ponto, não vírgula.

> **Erro clássico:** `3,14` **não** cria um float. Cria uma tupla `(3, 14)` de dois inteiros!

### Scientific notation

Python aceita notação científica com `e` ou `E`.

```python
3e8
3E8
1.5e-3
```

Interpretações:

- `3e8` significa `3 * 10**8`
- `1.5e-3` significa `1.5 * 10**-3`

### Strings

Strings são sequências de caracteres delimitadas por aspas simples ou duplas.

```python
"hello"
'world'
"123"
```

Ponto importante:

- `"123"` é string, não inteiro.

### Sistemas numéricos

| Sistema | Base | Prefixo | Dígitos válidos | Exemplo → Decimal | Conversão rápida |
|---|---|---|---|---|---|
| Decimal | 10 | *(nenhum)* | `0–9` | `42` → `42` | — |
| Binário | 2 | `0b` / `0B` | `0–1` | `0b1010` → `10` | `1*8 + 0*4 + 1*2 + 0*1 = 10` |
| Octal | 8 | `0o` / `0O` | `0–7` | `0o12` → `10` | `1*8 + 2*1 = 10` |
| Hexadecimal | 16 | `0x` / `0X` | `0–9`, `A–F` | `0x1A` → `26` | `1*16 + 10*1 = 26` |

Funções úteis para conferência (retornam `str` com o prefixo):

```python
bin(10)   # '0b1010'
oct(10)   # '0o12'
hex(26)   # '0x1a'
```

> **Pegadinha:** `0o8` ou `0b102` geram `SyntaxError` porque o dígito não pertence à base. E `010` (zero à esquerda sem `o`) também é `SyntaxError` em Python 3.

### Variáveis

Variável é um nome associado a um valor.

```python
age = 30
price = 19.99
name = "Ana"
```

Em Python, você não declara tipo explicitamente antes da atribuição. O nome passa a referenciar um objeto.

### Convenções de nomes

Regras de identificadores:

- podem conter letras, dígitos e `_`;
- não podem começar com dígito;
- não podem ser keywords;
- são case-sensitive.

Exemplos válidos:

```python
user_name = "erik"
_temp = 10
value2 = 20
```

Exemplos inválidos:

```python
2value = 20
user-name = "erik"
class = "A"
```

### Recomendações PEP 8

Para prova e prática profissional, o mínimo útil:

- variáveis e funções em `snake_case`;
- constantes em `UPPER_CASE`;
- nomes devem expressar intenção;
- evite abreviações obscuras;
- use 4 espaços por nível de indentação;
- coloque espaços ao redor de operadores binários.

Exemplos:

```python
user_age = 34
MAX_RETRIES = 5
```

Evite:

```python
ua = 34
mR = 5
```

## 1.4 Operadores e tipos adequados ao problema

### Operadores numéricos

#### Adição, subtração, multiplicação

```python
2 + 3   # 5
7 - 2   # 5
4 * 3   # 12
```

#### Divisão clássica `/`

Sempre retorna `float`.

```python
5 / 2    # 2.5
6 / 3    # 2.0
```

> **Pegadinha:** mesmo quando o resultado "parece inteiro", `/` sempre retorna `float` (`6 / 3 == 2.0`).

#### Módulo `%`

Retorna o resto da divisão inteira, mantendo sempre o **sinal do divisor** (lado direito) e obedecendo à identidade `a == (a // b) * b + (a % b)`:

```python
5 % 2    # 1
10 % 3   # 1
-5 % 2   # 1   porque (-5 // 2) == -3 -> (-3 * 2) + 1 == -5
5 % -2   # -1  porque (5 // -2) == -3 -> (-3 * -2) + (-1) == 5
```

> **Pegadinha:** se você vem de C, Java ou JS, cuidado — em Python `-5 % 2` é `1` (positivo), não `-1`. Sempre derive a partir do `//` (`floor`).

#### Divisão inteira `//`

Retorna o quociente arredondado para baixo (`floor`, ou seja, em direção a $-\infty$). Se qualquer operando for `float`, o resultado também é `float`:

```python
5 // 2     # 2
5 // 2.0   # 2.0
-5 // 2    # -3  (floor de -2.5 é -3, não -2)
-5 // 2.0  # -3.0
```

> **Pegadinha:** `//` com negativos **não** trunca em direção a zero — usa `floor`. Já `int(-5 / 2)` trunca para `-2`.

#### Exponenciação `**`

```python
2 ** 3       # 8
2 ** 3 ** 2  # 512 -> avaliado da direita para a esquerda: 2 ** (3 ** 2)
```

### Operadores de string

#### Concatenação `+`

```python
"Py" + "thon"  # "Python"
```

#### Repetição `*`

```python
"ha" * 3    # "hahaha"
3 * "ha"    # "hahaha"
"ha" * 0    # "" (string vazia, sem erro)
"ha" * -2   # "" (inteiro <= 0 retorna string vazia)
```

> **Pegadinha:** `"2" * 5` produz `"22222"`, não `10`. Multiplicar por `0` ou negativo retorna `""` sem erro, mas `"2" + 5` gera `TypeError`.

### Atribuição e operadores abreviados

```python
x = 10
x += 5   # 15
x -= 3   # 12
x *= 2   # 24
x /= 4   # 6.0
x //= 2
x %= 2
x **= 3
```

### Operadores unários e binários

Unário: atua sobre um operando.

```python
-5
+3
not True
~5
```

Binário: atua sobre dois operandos.

```python
2 + 3
4 * 5
True and False
5 & 3
```

### Prioridade e binding (associatividade)

Tabela de precedência do **mais alto (1)** ao **mais baixo (13)** cobrada no PCEP:

| Nível | Operadores | Binding (associatividade) | Pegadinha / exemplo |
|---:|---|---|---|
| 1 | `(...)` | — | Parênteses sempre vencem |
| 2 | `**` | **Direita → esquerda** | `2 ** 3 ** 2` → `2 ** 9` → `512` |
| 3 | `+x`, `-x`, `~x` *(unários)* | Direita → esquerda | `-2 ** 2` → `-(2 ** 2)` → `-4` |
| 4 | `*`, `/`, `//`, `%` | Esquerda → direita | `9 % 6 % 2` → `(9 % 6) % 2` → `1` |
| 5 | `+`, `-` *(binários)* | Esquerda → direita | `2 + 3 * 4` → `14` |
| 6 | `<<`, `>>` | Esquerda → direita | `1 << 2 + 1` → `1 << 3` → `8` |
| 7 | `&` | Esquerda → direita | Mais forte que `^` e `|` |
| 8 | `^` | Esquerda → direita | Mais forte que `|` |
| 9 | `|` | Esquerda → direita | Mais forte que `==`, `<` |
| 10 | `==`, `!=`, `<`, `<=`, `>`, `>=`, `in`, `is` | Encadeamento | `1 < 2 < 3` → `(1 < 2) and (2 < 3)` |
| 11 | `not` | Direita → esquerda | `not False and False` → `False` |
| 12 | `and` | Esquerda → direita | Mais forte que `or` |
| 13 | `or` | Esquerda → direita | Menor precedência lógica |

> **Pegadinha:** `**` vence os operadores unários à sua esquerda (`-2 ** 2 == -4`), mas o unário à direita se aplica ao expoente (`2 ** -2 == 0.25`). E quase todos os operadores binários associam da esquerda para a direita (`12 / 3 / 2 == 2.0`), **exceto `**`**.

### Operadores bitwise

Bitwise operam sobre bits de inteiros.

#### AND `&`

```python
5 & 3   # 1
```

Porque:

- `5` em binário: `101`
- `3` em binário: `011`
- resultado: `001`

#### OR `|`

```python
5 | 3   # 7
```

#### XOR `^`

```python
5 ^ 3   # 6
```

#### NOT `~`

```python
~5   # -6
```

> **Pegadinha:** em Python, `~` não é "inverter bits sem sinal". Para inteiros com sinal, memorize a fórmula exata: `~x == -(x + 1)` (`~5 == -6`, `~0 == -1`, `~-1 == 0`).

#### Shift left `<<` e Shift right `>>`

Regra mental rápida para não errar conta na prova:

- `x << n` equivale a `x * (2 ** n)` (desloca bits à esquerda);
- `x >> n` equivale a `x // (2 ** n)` (desloca bits à direita).

```python
5 << 1   # 10  (5 * 2)
5 << 2   # 20  (5 * 4)
5 >> 1   # 2   (5 // 2)
17 >> 2  # 4   (17 // 4)
```

### Operadores booleanos, curto-circuito e retorno real

- `not x`: sempre devolve `bool` (`True` ou `False`).
- `a and b`: avalia `a`; se for *falsy*, **para ali** (curto-circuito) e devolve `a`; caso contrário, devolve `b`.
- `a or b`: avalia `a`; se for *truthy*, **para ali** (curto-circuito) e devolve `a`; caso contrário, devolve `b`.

```python
not True           # False
True and False     # False
True or False      # True

# Retorno real com valores não-booleanos:
0 or "fallback"    # "fallback"
"ok" or "fallback" # "ok"
1 and 2            # 2
0 and (1 / 0)      # 0 (curto-circuito evita ZeroDivisionError!)
```

> **Pegadinha:** `and` e `or` **não** retornam obrigatoriamente `True`/`False` — retornam o **último operando avaliado**. Só `not` sempre devolve `bool`.

### Operadores relacionais, comparações encadeadas e identidade (`is`)

```python
==  # igualdade de valor
!=  # diferença de valor
>   # maior que
>=  # maior ou igual
<   # menor que
<=  # menor ou igual
```

Exemplos:

```python
3 == 3       # True
3 != 4       # True
5 < 2        # False
1 == 1.0     # True (mesmo valor numérico)
1 == True    # True (bool é subclasse de int)
```

#### Comparações encadeadas

Python permite encadear comparações como na matemática — `a < b < c` equivale a `(a < b) and (b < c)`:

```python
x = 5
1 < x < 10    # True
1 < 5 == 5    # True
1 == 1 == 2   # False
```

#### Identidade: `is` e `is not` vs `==`

- `==` compara **valor** (conteúdo);
- `is` compara **identidade** (se ambos os nomes apontam para o **mesmo objeto na memória**).

```python
a = [1, 2]
b = [1, 2]
c = a

a == b   # True  (mesmo conteúdo)
a is b   # False (objetos distintos na memória)
a is c   # True  (mesmo objeto)
```

> **Pegadinha:** use `is None` / `is not None` para testar `None`, mas **nunca** use `is` para comparar igualdade de strings, listas ou números.

### Precisão de floating point

Floats não representam todos os decimais exatamente em binário.

Exemplo clássico:

```python
0.1 + 0.2 == 0.3  # False
```

Isso não é bug de Python; é característica da representação binária de ponto flutuante.

Para comparar floats, prefira tolerância:

```python
abs((0.1 + 0.2) - 0.3) < 1e-9
```

### Type casting

Conversão explícita de tipo:

```python
int("10")     # 10
float("3.14") # 3.14
str(123)      # "123"
```

Pegadinhas:

```python
int(3.99)     # 3
```

`int()` trunca a parte decimal; não arredonda.

```python
int("3.14")   # ValueError
```

Para isso, primeiro converta para `float`.

## 1.5 Entrada e saída no console

### print()

`print()` escreve no console.

```python
print("Hello, world!")
```

Você pode passar vários argumentos:

```python
print("My", "name", "is", "Python")
```

### Parâmetro `sep=`

Define o separador entre os argumentos.

```python
print("2026", "05", "04", sep="-")
```

Saída:

```text
2026-05-04
```

### Parâmetro `end=`

Define como a linha termina. O padrão é `\n`.

```python
print("Hello", end=" ")
print("world")
```

Saída:

```text
Hello world
```

### input()

`input()` lê dados do usuário e sempre retorna `str`.

```python
name = input("Nome: ")
```

Mesmo que o usuário digite `123`, o retorno é `"123"`.

### int() e float() com input()

Para usar números, converta explicitamente:

```python
age = int(input("Idade: "))
height = float(input("Altura: "))
```

Erro clássico:

```python
x = input("x: ")
y = input("y: ")
print(x + y)
```

Se o usuário digitar `2` e `3`, o resultado será:

```text
23
```

porque houve concatenação de strings.

Forma correta:

```python
x = int(input("x: "))
y = int(input("y: "))
print(x + y)
```

## Pegadinhas de prova

- `input()` sempre devolve `str` — somar duas entradas sem converter concatena texto (`"2" + "3" == "23"`).
- `/` sempre devolve `float` (`6 / 3 == 2.0`).
- `//` usa `floor` (inclusive com negativos: `-5 // 2 == -3`) e `%` mantém o sinal do divisor (`-5 % 2 == 1`).
- `**` é associativo da direita para a esquerda (`2 ** 3 ** 2 == 512`) e vence o `-` unário (`-2 ** 2 == -4`).
- `"3" * 2 == "33"`, `"3" * 0 == ""`, `"3" * -2 == ""`; já `"3" + 2` levanta `TypeError`.
- `True` e `False` começam com maiúscula e são subclasses de `int` (`True == 1`, `True + True == 2`).
- `bool("False")` e `bool([0])` são `True` (apenas string/coleção vazia, `0`, `0.0`, `False` e `None` são *falsy*).
- `and` e `or` fazem curto-circuito e devolvem o último operando avaliado, não necessariamente `bool`.
- `~x == -(x + 1)`; `x << n` multiplica por `2 ** n` e `x >> n` faz `// (2 ** n)`.
- `3,14` cria tupla `(3, 14)`, não `float`; `.5` e `5.` são floats válidos; `1_000` é `int`.
- `int()` trunca para zero (`int(-3.9) == -3`), não arredonda; `int("3.14")` levanta `ValueError`.
- `==` compara valor; `is` compara identidade de objeto na memória.
- Floats têm imprecisão binária (`0.1 + 0.2 == 0.3` é `False`).

## Perguntas de revisão

### 1. O que é impresso?

```python
print(2 ** 3 ** 2)
```

Resposta:

```text
512
```

**Por quê:** `**` tem associatividade **direita → esquerda**, então `2 ** 3 ** 2` é avaliado como `2 ** (3 ** 2) == 2 ** 9 == 512`.

**Pegadinha comum:** avaliar da esquerda para a direita dá `(2 ** 3) ** 2 == 64` (erro clássico).

### 2. O que é impresso?

```python
print(-2 ** 2)
```

Resposta:

```text
-4
```

**Por quê:** a exponenciação `**` (nível 2) tem precedência maior que o menos unário `-` (nível 3), então Python interpreta como `-(2 ** 2)`.

**Pegadinha comum:** ler como `(-2) ** 2 == 4`.

### 3. O que é impresso?

```python
print(-5 // 2, -5 % 2)
```

Resposta:

```text
-3 1
```

**Por quê:** `//` arredonda para baixo (`floor(-2.5) == -3`), e `%` preserva o sinal do divisor (`-3 * 2 + 1 == -5`).

**Pegadinha comum:** aplicar regra de C/Java e responder `-2 -1`.

### 4. O que é impresso?

```python
print(len("x" * -2), "2" * 3 + "4")
```

Resposta:

```text
0 2224
```

**Por quê:** multiplicar string por inteiro `<= 0` devolve `""` (comprimento `0`, sem erro), `"2" * 3` gera `"222"` e `+ "4"` concatena para `"2224"`.

### 5. O que é impresso?

```python
print(5 // 2, 5 / 2, 6 / 3)
```

Resposta:

```text
2 2.5 2.0
```

**Por quê:** `//` com dois inteiros retorna `int` (`2`), enquanto `/` **sempre** retorna `float` — até quando a divisão é exata (`6 / 3 == 2.0`).

### 6. O que é impresso?

```python
print(0 or "Python", True + True, bool("False"))
```

Resposta:

```text
Python 2 True
```

**Por quê:** `0` é *falsy*, então `or` retorna o segundo operando (`"Python"`); `True` vale `1` em operações aritméticas (`1 + 1 == 2`); `"False"` é string não vazia, logo *truthy* (`True`).

### 7. O que acontece aqui?

```python
print(int("3.14"))
```

Resposta:

- Levanta `ValueError`.

**Por quê:** `int()` aceita strings que representem inteiros válidos (`"3"`), não strings com ponto decimal. Para converter `"3.14"` em `3`, é preciso fazer `int(float("3.14"))`.

## Checklist final

- Sei diferenciar `lexis`, `syntax` e `semantics`, e o papel de interpretador vs compilador.
- Sei identificar keywords, regras de indentação e comentários.
- Sei usar literais (`int`, `float`, `bool`, `str`, `None`), `_` em números e notação científica.
- Sei converter e ler bases binária (`0b`), octal (`0o`), decimal e hexadecimal (`0x`).
- Sei quais valores são *falsy* e que `bool` é subclasse de `int`.
- Domino operadores aritméticos (inclusive `/` sempre `float`, `//` e `%` negativos) e bitwise (`&`, `|`, `^`, `~`, `<<`, `>>`).
- Domino a tabela de precedência e associatividade (especialmente `**` e unários).
- Entendo curto-circuito de `and`/`or`, comparações encadeadas e `is` vs `==`.
- Sei por que floats falham em igualdade exata e como `int()` trunca.
- Sei usar `print()` com `sep=` e `end=`, e `input()` com conversão explícita.
