# Bloco 3 - Data Collections: Tuples, Dictionaries, Lists and Strings

## Escopo do bloco

Este bloco é onde muita gente acerta a teoria geral e erra no detalhe operacional — **peso no exame PCEP-30-02: 25% (~7–8 de 30 questões)**. O exame costuma explorar:

- mutabilidade vs imutabilidade;
- indexação e slicing (incluindo passo negativo);
- aliasing vs cópia rasa;
- comportamento de métodos que mutam a coleção (e retornam `None`);
- diferença entre iterar por lista, tupla, dicionário e string.

| Coleção | Sintaxe | Ordenada? | Mutável? | Duplicatas? | Acesso por | `in` verifica |
|---|---|---|---|---|---|---|
| `list` | `[1, 2]` | Sim | **Sim** | Sim | Índice (`0..n-1`) | Elemento |
| `tuple` | `(1, 2)` / `1, 2` | Sim | Não | Sim | Índice (`0..n-1`) | Elemento |
| `dict` | `{"a": 1}` | Sim (inserção) | **Sim** | Chaves únicas | Chave imutável | **Chave** |
| `str` | `"abc"` | Sim | Não | Sim | Índice (`0..n-1`) | **Substring** |

Objetivos cobertos:

- PCEP-30-02 3.1 - Lists
- PCEP-30-02 3.2 - Tuples
- PCEP-30-02 3.3 - Dictionaries
- PCEP-30-02 3.4 - Strings

## 3.1 Coletar e processar dados com listas

### O que é uma lista

Lista é uma coleção:

- ordenada;
- mutável;
- indexada;
- capaz de armazenar tipos mistos.

Exemplo:

```python
numbers = [10, 20, 30]
mixed = [1, "two", 3.0, True]
```

### Construção de vetores

No contexto da prova, "vector" normalmente significa lista unidimensional.

```python
empty = []
names = ["Ana", "Bruno", "Carla"]
zeros = [0, 0, 0]
```

### Indexação

Índices começam em `0`.

```python
numbers = [10, 20, 30]

numbers[0]   # 10
numbers[1]   # 20
numbers[2]   # 30
```

Índices negativos contam a partir do final:

```python
numbers[-1]  # 30
numbers[-2]  # 20
```

Tentativa de acessar índice inexistente levanta `IndexError`.

### Slicing

Slicing usa a forma:

```python
sequence[start:stop:step]
```

Exemplos:

```python
numbers = [10, 20, 30, 40, 50]

numbers[1:4]     # [20, 30, 40]
numbers[:3]      # [10, 20, 30]
numbers[2:]      # [30, 40, 50]
numbers[::2]     # [10, 30, 50]
numbers[::-1]    # [50, 40, 30, 20, 10]
numbers[4:1:-1]  # [50, 40, 30] (começa no índice 4, anda para trás, exclui índice 1)
numbers[1:4:-1]  # [] (passo negativo com start < stop resulta em lista vazia!)
```

> **Pegadinha:** o limite final `stop` é excluído; slicing **sempre cria uma nova lista** e **nunca levanta `IndexError`** mesmo com índices fora da faixa (`numbers[10:20] == []`). Com passo negativo, `start` precisa ser maior que `stop` para retornar elementos.

### `len()`

Retorna a quantidade de elementos.

```python
numbers = [10, 20, 30]
len(numbers)   # 3
```

### Métodos de lista

#### `append()` vs `extend()` e operadores `+` / `*`

`append(x)` adiciona **um único elemento** ao final (mesmo que `x` seja outra lista). `extend(iterable)` desempacota os elementos no final:

```python
a = [1, 2]
a.append([3, 4])   # [1, 2, [3, 4]] -> len == 3

b = [1, 2]
b.extend([3, 4])   # [1, 2, 3, 4]   -> len == 4
```

Operadores `+` e `*` criam **nova lista**:

```python
[1, 2] + [3, 4]   # [1, 2, 3, 4]
[0] * 3           # [0, 0, 0]
```

#### `insert()`

Insere **antes** do índice informado:

```python
numbers = [1, 3]
numbers.insert(1, 2)    # [1, 2, 3]
numbers.insert(-1, 99)  # [1, 2, 99, 3] -> atenção: entra ANTES do último!
```

> **Pegadinha:** `lst.insert(-1, x)` **não** insere no final — insere antes do último elemento. Índices muito grandes apenas colocam no final (sem `IndexError`).

#### `index()`

Retorna a posição da primeira ocorrência.

```python
letters = ["a", "b", "c", "b"]
letters.index("b")   # 1
```

> **Pegadinha:** se o valor não existir, `index()` levanta `ValueError`.

#### `remove()`

Remove apenas a **primeira** ocorrência pelo valor (e levanta `ValueError` se não existir):

```python
letters = ["a", "b", "c", "b"]
letters.remove("b")   # ["a", "c", "b"]
```

#### `pop()`

Remove e **retorna** o item no índice informado (padrão: último elemento `-1`; índice inválido gera `IndexError`):

```python
numbers = [10, 20, 30]
last = numbers.pop()     # 30 -> numbers vira [10, 20]
first = numbers.pop(0)   # 10 -> numbers vira [20]
```

#### `sort()` e `reverse()`

Ordenam/invertem a **própria lista** e retornam `None`:

```python
numbers = [3, 1, 2]
ret = numbers.sort(reverse=True)   # numbers == [3, 2, 1], ret is None
numbers.reverse()                  # numbers == [1, 2, 3]
```

> **Pegadinha:** `sort()` e `reverse()` sempre retornam `None` — escrever `x = nums.sort()` faz `x` virar `None`! Além disso, ordenar tipos incompatíveis (ex.: `[1, "a"].sort()`) levanta `TypeError`.

#### `count()`

Conta ocorrências.

```python
letters = ["a", "b", "a"]
letters.count("a")   # 2
```

### Tabela-resumo: mutação in-place (`None`) vs retorno de valor

| Operação | Muta a lista original? | O que retorna? | Erro comum |
|---|---|---|---|
| `lst.append(x)` | **Sim** | `None` | `x = lst.append(1)` → `x` vira `None` |
| `lst.extend(it)` | **Sim** | `None` | Confundir com `append()` |
| `lst.insert(i, x)` | **Sim** | `None` | `insert(-1, x)` entra antes do último |
| `lst.remove(x)` | **Sim** | `None` | `ValueError` se `x` não existir |
| `lst.sort()` / `lst.reverse()` | **Sim** | `None` | `TypeError` com tipos mistos |
| `lst.pop(i)` | **Sim** | **Elemento removido** | `IndexError` em lista vazia / índice inválido |
| `sorted(lst)` | Não | **Nova lista** | Não altera `lst` |
| `lst[:]` / `lst.copy()` | Não | **Nova lista (cópia rasa)** | Itens mutáveis internos seguem compartilhados |

### Funções `len()` e `sorted()`

`len()` retorna o tamanho; `sorted()` devolve uma **nova lista** ordenada sem alterar a original (e aceita `reverse=True`):

```python
numbers = [3, 1, 2]
ordered = sorted(numbers)               # [1, 2, 3]; numbers segue [3, 1, 2]
desc = sorted(numbers, reverse=True)    # [3, 2, 1]
```

### Instrução `del` e troca de variáveis (*swap*)

`del` remove por índice, por fatia ou apaga o próprio nome da variável:

```python
numbers = [10, 20, 30, 40]
del numbers[1]     # [10, 30, 40]
del numbers[1:3]   # [10]
del numbers[:]     # [] (esvazia a lista IN-PLACE, mantendo o objeto)
del numbers        # remove a variável -> usar numbers depois gera NameError
```

> **Pegadinha:** `del a[:]` limpa a lista existente (aliases como `b = a` também ficam vazios `[]`). Já `del a` apenas apaga o nome `a` (se `b = a` existia, `b` continua apontando para a lista intacta!).

Troca de valores sem variável auxiliar (usa empacotamento/desempacotamento de tupla):

```python
a, b = 1, 2
a, b = b, a   # a == 2, b == 1
```

### Iterando listas com `for`

```python
numbers = [10, 20, 30]

for number in numbers:
    print(number)
```

### Inicializando listas em loops

Padrão comum:

```python
squares = []

for n in range(5):
    squares.append(n * n)
```

Resultado:

```python
[0, 1, 4, 9, 16]
```

### Operadores `in` e `not in`

```python
numbers = [10, 20, 30]

20 in numbers      # True
99 not in numbers  # True
```

### List comprehensions

Forma compacta de criar listas.

```python
squares = [n * n for n in range(5)]
```

Equivalente conceitual ao loop anterior.

Também podem filtrar:

```python
evens = [n for n in range(10) if n % 2 == 0]
```

### Cópia, alias e cloning

```diagram
aliasing
```

> **Pegadinha:** `b = a` **não** copia a lista; ambos os nomes apontam para o **mesmo objeto na memória**.

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)  # [1, 2, 3, 4]
```

Para criar uma **cópia rasa** (nova lista externa):

```python
a = [1, 2, 3]
b = a[:]        # ou list(a) ou a.copy()
```

Ponto importante:

- cópia rasa duplica a lista externa;
- objetos internos continuam compartilhados se forem mutáveis.

### Listas em listas: matrizes e cubos

Matriz:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
]
matrix[0][1]   # 2
matrix[1][2]   # 6
```

```diagram
matrix-alias
```

> **Pegadinha clássica:** `[[0] * 3] * 2` repete a **referência** da mesma linha interna duas vezes — alterar `matrix[0][1]` altera todas as linhas!

```python
matrix = [[0] * 3] * 2
matrix[0][1] = 9
print(matrix)   # [[0, 9, 0], [0, 9, 0]]
```

Forma segura (cria uma nova lista para cada linha):

```python
matrix = [[0 for _ in range(3)] for _ in range(2)]
```

Cubo ou estrutura 3D:

```python
cube = [
    [
        [1, 2],
        [3, 4],
    ],
    [
        [5, 6],
        [7, 8],
    ],
]
```

Acesso:

```python
cube[0][1][0]   # 3
cube[1][0][1]   # 6
```

O mesmo cuidado com aliasing de listas internas vale para cubos e outras estruturas aninhadas.

## 3.2 Coletar e processar dados com tuplas

### O que é uma tupla

Tupla é uma coleção:

- ordenada;
- indexada;
- imutável.

```python
point = (10, 20)
```

### Construção, sintaxe sem parênteses e unpacking

O que realmente cria uma tupla é a **vírgula**, não os parênteses:

```python
empty_tuple = ()
colors = ("red", "green", "blue")
without_parens = 1, 2, 3   # (1, 2, 3) -> tupla!
single_a = (1,)            # tupla de 1 elemento
single_b = 1,              # também é tupla de 1 elemento!
```

> **Pegadinha:** `t = (1)` é apenas `int` (os parênteses são só agrupamento matemático). Para 1 elemento, a vírgula é obrigatória: `(1,)` ou `1,`.

Operadores `+`, `*` e desempacotamento (*unpacking*):

```python
(1, 2) + (3,)   # (1, 2, 3)
(1, 2) * 2      # (1, 2, 1, 2)

x, y, z = (10, 20, 30)   # x=10, y=20, z=30
```

### Indexação e slicing

```python
colors = ("red", "green", "blue")

colors[0]    # "red"
colors[-1]   # "blue"
colors[1:]   # ("green", "blue")
```

### Imutabilidade

Não é possível alterar nem apagar um elemento individual:

```python
colors = ("red", "green", "blue")
colors[0] = "black"   # TypeError
del colors[0]         # TypeError
del colors            # VÁLIDO: apaga a variável inteira
```

### Listas dentro de tuplas e tuplas dentro de listas

```python
# Tupla contendo uma lista mutável:
data = ([1, 2], (3, 4))
data[0].append(99)   # VÁLIDO! Resultado: ([1, 2, 99], (3, 4))

# Lista contendo tuplas imutáveis (muito comum para coordenadas/registros):
points = [(0, 0), (1, 2)]
points.append((3, 4))   # VÁLIDO (muta a lista externa)
# points[0][0] = 9      # TypeError (a tupla interna é imutável)
```

> **Pegadinha:** a imutabilidade da tupla protege apenas as **referências** guardadas nela — se um dos elementos for uma `list` ou `dict`, esse objeto interno ainda pode ser mutado.

## 3.3 Coletar e processar dados com dicionários

### O que é um dicionário

Dicionário mapeia chaves para valores.

```python
student = {
    "name": "Ana",
    "age": 21,
    "passed": True,
}
```

### Construção

```python
empty = {}
person = {"name": "Bruno", "city": "Recife"}
```

### Regras de chaves (imutabilidade e unicidade)

Desde o Python 3.7, dicionários preservam a **ordem de inserção**. Regras cruciais sobre chaves:

- chaves precisam ser **imutáveis / hashable** (`str`, `int`, `float`, `bool`, `tuple` só de imutáveis);
- listas e dicionários **não** podem ser chaves (`TypeError: unhashable type`);
- chaves repetidas no literal mantêm apenas o **último valor**;
- `1` e `True` têm o mesmo valor/hash (`{1: "a", True: "b"}` resulta em `{1: "b"}`, com `len == 1`!).

```python
d = {"a": 1, "a": 2}     # {"a": 2}
len({1: "a", True: "b"}) # 1 -> True sobrescreve a chave 1!
# {[1, 2]: "x"}          # TypeError: unhashable type: 'list'
```

### Indexação por chave e `get()`

```python
person = {"name": "Bruno", "city": "Recife"}
person["name"]              # "Bruno"
person.get("age")           # None (não levanta erro)
person.get("age", 0)        # 0 (valor padrão)
```

> **Pegadinha:** acessar chave inexistente com `[]` levanta `KeyError`. Já `dict.get(chave, padrao)` devolve `None` (ou o padrão) sem erro.

### Adicionar, atualizar e remover chaves

```python
person = {"name": "Bruno"}
person["city"] = "Recife"
person.update({"name": "Carlos", "age": 30})   # atualiza/insere várias chaves
len(person)                                     # 3

del person["city"]             # remove chave (KeyError se não existir)
age = person.pop("age")        # remove e retorna o valor (30)
last_pair = person.popitem()   # remove e retorna último par (chave, valor)
person.clear()                 # esvazia o dicionário -> {}
```

### Iterando por dicionários

Iteração padrão percorre chaves:

```python
person = {"name": "Bruno", "city": "Recife"}

for key in person:
    print(key)
```

### `keys()`, `values()` e `items()`

```python
person = {"name": "Bruno", "city": "Recife"}

for key in person.keys():
    print(key)

for value in person.values():
    print(value)

for key, value in person.items():
    print(key, value)
```

### Verificando existência de chaves

```python
person = {"name": "Bruno", "city": "Recife"}

"name" in person      # True
"age" not in person   # True
```

Pegadinha importante:

- `in` em dicionário verifica chaves, não valores.

```python
"Bruno" in person   # False
```

## 3.4 Operar com strings

### O que é string

String é sequência imutável de caracteres.

```python
text = "Python"
```

### Construção

```python
single = 'hello'
double = "world"
```

### Indexação e slicing

```python
text = "Python"

text[0]    # "P"
text[-1]   # "n"
text[1:4]  # "yth"
text[::-1] # "nohtyP"
```

### Imutabilidade

```python
text = "Python"
text[0] = "J"
```

Isso levanta `TypeError`.

Para "alterar" string, você cria outra:

```python
text = "Python"
text = "J" + text[1:]
```

### Escape com `\`

Exemplos comuns:

```python
"\n"   # nova linha
"\t"   # tab
"\\"   # barra invertida literal
"\""   # aspas duplas literais
"\'"   # aspas simples literais
```

### Aspas e apóstrofos dentro de strings

Você pode alternar delimitadores:

```python
"It's fine"
'He said "hello"'
```

Ou usar escape:

```python
'It\'s fine'
"He said \"hello\""
```

### Strings multilinha

Use aspas triplas:

```python
message = """linha 1
linha 2
linha 3"""
```

### Comprimento (`len()`), escapes, `in` e comparação lexicográfica

> **Pegadinha clássica do PCEP (`len()` com escape e multilinha):** cada sequência de escape (`\n`, `\t`, `\\`, `\"`) conta como **apenas 1 caractere**, e cada quebra de linha dentro de `"""..."""` também conta como **1 caractere** (`\n`).

```python
len("Python")    # 6
len("\n")        # 1 (não 2!)
len("\\")        # 1 (barra invertida literal)
len("""a
b""")            # 3 ('a', '\n', 'b')
```

Pertinência de substring (`in` / `not in`):

```python
"th" in "Python"      # True
"py" in "Python"      # False (case-sensitive!)
"" in "Python"        # True (string vazia está em qualquer string)
```

Comparação lexicográfica (baseada no código Unicode / ASCII — `ord()` e `chr()`):

- dígitos (`'0'..'9'`, 48–57) < maiúsculas (`'A'..'Z'`, 65–90) < minúsculas (`'a'..'z'`, 97–122).

```python
"a" > "Z"     # True  (ord('a') == 97 > ord('Z') == 90)
"10" < "2"    # True  (compara caractere a caractere: '1' < '2')
ord("A")      # 65
chr(65)       # "A"
```

### Métodos básicos de string

> **Lembrete:** strings são imutáveis — **todos** os métodos de string devolvem uma **nova** string sem alterar a original.

| Método | Comportamento | Exemplo → Resultado |
|---|---|---|
| `lower()` / `upper()` | Converte caixa | `"Py".lower()` → `"py"` |
| `strip()` | Remove espaços/quebras nas pontas | `" hi \n".strip()` → `"hi"` |
| `find(sub)` | Índice da 1ª ocorrência ou **`-1`** | `"banana".find("x")` → `-1` |
| `index(sub)` | Igual a `find()`, mas levanta **`ValueError`** | `"banana".index("x")` → `ValueError` |
| `replace(a, b)` | Substitui todas as ocorrências | `"banana".replace("na", "NA")` → `"baNANA"` |
| `split()` *(sem arg)* | Quebra em qualquer sequência de espaços | `"a  b\tc".split()` → `["a", "b", "c"]` |
| `split(" ")` *(com arg)* | Quebra em cada espaço literal | `"a  b".split(" ")` → `["a", "", "b"]` |
| `sep.join(iter)` | Une strings de um iterável | `"-".join(["a", "b"])` → `"a-b"` |
| `count(sub)` | Conta ocorrências não sobrepostas | `"banana".count("a")` → `3` |
| `startswith()` / `endswith()` | Testa prefixo / sufixo | `"python".startswith("py")` → `True` |

## Pegadinhas de prova

- `list.sort()`, `reverse()`, `append()`, `extend()`, `insert()`, `remove()` mutam a lista e retornam **`None`**.
- `sorted(list)` e `list[:]` retornam **nova lista** sem alterar a original.
- `remove()` remove a 1ª ocorrência por valor (`ValueError` se faltar); `del` e `pop()` removem por índice/chave (`pop()` retorna o item).
- `lst.insert(-1, x)` insere **antes** do último elemento, não no final.
- `del a[:]` limpa a lista in-place (afeta aliases); `del a` apaga apenas o nome `a`.
- Slicing exclui `stop`, nunca levanta `IndexError`, e com passo negativo precisa `start > stop` (`a[1:4:-1] == []`).
- `b = a` cria alias (mesmo objeto); `a[:]` / `a.copy()` faz cópia rasa; `[[0] * 3] * 2` compartilha a mesma linha interna.
- `(1)` é `int`; `(1,)` ou `1,` é tupla — a vírgula cria a tupla.
- Tupla é imutável, mas um objeto mutável dentro dela (`([1],)`) ainda pode ser modificado.
- Em `dict`: chaves devem ser imutáveis/hashable (lista dá `TypeError`), `1` e `True` colidem, `in` testa **chaves**, `[]` levanta `KeyError` e `get()` devolve `None`/padrão.
- Em `str`: `len("\n") == 1`, `len("""a\nb""") == 3`, `"10" < "2"` é `True`, `find()` retorna `-1` e `index()` levanta `ValueError`.
- Métodos de string nunca alteram a string original.

## Perguntas de revisão

### 1. O que é impresso?

```python
numbers = [10, 20, 30, 40, 50]
print(numbers[1:3], numbers[1:4:-1])
```

Resposta:

```text
[20, 30] []
```

**Por quê:** `numbers[1:3]` pega índices `1` e `2` (exclui `3`). Já `numbers[1:4:-1]` anda para trás (`step = -1`) partindo de `1` em direção a `4`, o que nunca alcança `4` e resulta em `[]` sem erro.

### 2. O que é impresso?

```python
a = [1, 2]
b = a
del a[:]
print(b)
```

Resposta:

```text
[]
```

**Por quê:** `a` e `b` apontam para a **mesma lista**. `del a[:]` esvazia essa lista in-place, logo `b` também fica vazia. (Se fosse `del a`, `b` continuaria `[1, 2]`.)

### 3. O que é impresso?

```python
matrix = [[0] * 2] * 2
matrix[0][1] = 9
print(matrix)
```

Resposta:

```text
[[0, 9], [0, 9]]
```

**Por quê:** `* 2` duplica a **referência** da mesma lista interna `[0, 0]`, não cria duas listas independentes. Alterar `matrix[0][1]` reflete em `matrix[1][1]`.

### 4. O que é impresso?

```python
nums = [3, 1, 2]
res = nums.sort()
print(res, nums)
```

Resposta:

```text
None [1, 2, 3]
```

**Por quê:** `list.sort()` ordena a lista in-place e sempre retorna `None`. Para obter uma nova lista ordenada mantendo `nums`, usa-se `sorted(nums)`.

### 5. Qual é o tipo de `t1` e `t2`?

```python
t1 = (1)
t2 = 1,
print(type(t1).__name__, type(t2).__name__)
```

Resposta:

```text
int tuple
```

**Por quê:** parênteses sozinhos em `(1)` são apenas agrupamento (`int`). É a **vírgula** em `1,` (ou `(1,)`) que cria uma tupla de 1 elemento.

### 6. O que é impresso?

```python
d = {1: "a", True: "b", "x": 10}
print(len(d), "a" in d, d.get("y", -1))
```

Resposta:

```text
2 False -1
```

**Por quê:** `1 == True` e têm o mesmo hash, então `True: "b"` sobrescreve a chave `1` (`len == 2`); `"a"` é valor, não chave (`in` testa chaves → `False`); `get("y", -1)` devolve `-1` em vez de `KeyError`.

### 7. O que é impresso?

```python
s = """a\nb"""
print(len(s), len("\\"), "10" < "2")
```

Resposta:

```text
3 1 True
```

**Por quê:** `\n` e `\\` contam como **1 caractere** cada (`'a'`, `'\n'`, `'b'` → `3`); e `"10" < "2"` compara lexicograficamente o primeiro caractere (`'1' < '2'` → `True`).

### 8. O que é impresso?

```python
data = ([1, 2], 3)
data[0].append(4)
print(data)
```

Resposta:

```text
([1, 2, 4], 3)
```

**Por quê:** a tupla não permite trocar `data[0] = ...`, mas a lista dentro de `data[0]` continua sendo um objeto mutável e aceita `.append(4)`.

## Checklist final

- Sei comparar `list`, `tuple`, `dict` e `str` em mutabilidade, sintaxe, acesso e operador `in`.
- Sei prever slicing com índices negativos e passo negativo (inclusive casos que retornam `[]`).
- Sei distinguir métodos que mutam e retornam `None` (`sort`, `reverse`, `append`, `extend`, `insert`, `remove`) dos que retornam valor (`pop`, `sorted`).
- Entendo alias (`b = a`), cópia rasa (`a[:]`), `del a[:]` vs `del a` e o bug de `[[0] * 3] * 2`.
- Sei criar tuplas com e sem parênteses, tupla de 1 elemento (`(1,)`), fazer *unpacking* e sei o comportamento de lista dentro de tupla.
- Sei as regras de chaves de dicionário (imutabilidade, colisão `1`/`True`), `get()`, `update()`, `pop()`, `popitem()` e iteração com `keys()`/`values()`/`items()`.
- Sei contar `len()` de strings com escapes (`\n`, `\\`) e aspas triplas.
- Sei comparar strings lexicograficamente (`"10" < "2"`, `"a" > "Z"`) e diferenciar `find()` de `index()` e `split()` de `split(" ")`.
