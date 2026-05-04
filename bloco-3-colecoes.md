# Bloco 3 - Data Collections: Tuples, Dictionaries, Lists and Strings

## Escopo do bloco

Este bloco é onde muita gente acerta a teoria geral e erra no detalhe operacional. O exame costuma explorar:

- mutabilidade vs imutabilidade;
- indexação e slicing;
- aliasing vs cópia real;
- comportamento de métodos que mutam a coleção;
- diferença entre iterar por lista, tupla, dicionário e string.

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

numbers[1:4]   # [20, 30, 40]
numbers[:3]    # [10, 20, 30]
numbers[2:]    # [30, 40, 50]
numbers[::2]   # [10, 30, 50]
numbers[::-1]  # [50, 40, 30, 20, 10]
```

Pontos críticos:

- o limite final `stop` é excluído;
- slicing cria uma nova lista;
- slicing fora da faixa não levanta erro, apenas ajusta os limites.

### `len()`

Retorna a quantidade de elementos.

```python
numbers = [10, 20, 30]
len(numbers)   # 3
```

### Métodos de lista

#### `append()`

Adiciona no final.

```python
numbers = [1, 2]
numbers.append(3)
```

Resultado:

```python
[1, 2, 3]
```

#### `insert()`

Insere em uma posição específica.

```python
numbers = [1, 3]
numbers.insert(1, 2)
```

Resultado:

```python
[1, 2, 3]
```

#### `index()`

Retorna a posição da primeira ocorrência.

```python
letters = ["a", "b", "c", "b"]
letters.index("b")   # 1
```

Pegadinha:

- se o valor não existir, levanta `ValueError`.

#### `remove()`

Remove pelo valor.

```python
letters = ["a", "b", "c"]
letters.remove("b")
```

Resultado:

```python
["a", "c"]
```

#### `pop()`

Remove e retorna um item, normalmente o último se nenhum índice for passado.

```python
numbers = [10, 20, 30]
last = numbers.pop()   # 30
```

#### `sort()`

Ordena a própria lista.

```python
numbers = [3, 1, 2]
numbers.sort()
```

Resultado:

```python
[1, 2, 3]
```

Pegadinha importante:

- `sort()` altera a lista e retorna `None`.

#### `reverse()`

Inverte a ordem da própria lista.

```python
numbers = [1, 2, 3]
numbers.reverse()
```

Resultado:

```python
[3, 2, 1]
```

#### `count()`

Conta ocorrências.

```python
letters = ["a", "b", "a"]
letters.count("a")   # 2
```

### Funções `len()` e `sorted()`

`len()` já foi coberta. `sorted()` é diferente de `sort()`.

```python
numbers = [3, 1, 2]
ordered = sorted(numbers)
```

Resultado:

- `ordered` recebe `[1, 2, 3]`;
- `numbers` permanece `[3, 1, 2]`.

Resumo:

- `list.sort()` muta;
- `sorted(list)` devolve nova lista.

### Instrução `del`

`del` remove por índice ou slice.

```python
numbers = [10, 20, 30, 40]
del numbers[1]
```

Resultado:

```python
[10, 30, 40]
```

Também funciona com fatias:

```python
numbers = [10, 20, 30, 40]
del numbers[1:3]
```

Resultado:

```python
[10, 40]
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

Pegadinha central de Python básico:

```python
a = [1, 2, 3]
b = a
```

Aqui, `a` e `b` referenciam a mesma lista.

```python
b.append(4)
print(a)  # [1, 2, 3, 4]
```

Para copiar a lista:

```python
a = [1, 2, 3]
b = a[:]
```

ou:

```python
b = list(a)
```

ou:

```python
b = a.copy()
```

Isso cria cópia rasa.

Ponto importante para alguém pleno:

- cópia rasa duplica a lista externa;
- objetos internos continuam compartilhados se forem mutáveis.

### Listas em listas: matrizes e cubos

Matriz:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
]
```

Acesso:

```python
matrix[0][1]   # 2
matrix[1][2]   # 6
```

Pegadinha clássica:

```python
matrix = [[0] * 3] * 2
matrix[0][1] = 9
```

Resultado:

```python
[[0, 9, 0], [0, 9, 0]]
```

Isso acontece porque as linhas internas são a mesma lista repetida por referência.

Forma segura:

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

### Construção

```python
empty_tuple = ()
colors = ("red", "green", "blue")
```

Tupla de um único elemento exige vírgula:

```python
t = (1,)
```

Pegadinha:

```python
t = (1)
```

Isso é apenas um `int`, não uma tupla.

### Indexação e slicing

```python
colors = ("red", "green", "blue")

colors[0]    # "red"
colors[-1]   # "blue"
colors[1:]   # ("green", "blue")
```

### Imutabilidade

Não é possível alterar um elemento diretamente.

```python
colors = ("red", "green", "blue")
colors[0] = "black"
```

Isso levanta `TypeError`.

### Tuplas vs listas

Semelhanças:

- ambas são ordenadas;
- ambas aceitam indexação e slicing;
- ambas podem conter tipos mistos;
- ambas podem ser iteradas com `for`.

Diferenças:

- lista é mutável;
- tupla é imutável;
- lista usa `[]`;
- tupla usa `()`.

### Listas dentro de tuplas e tuplas dentro de listas

```python
data = ([1, 2], (3, 4))
```

Ponto sutil:

- a tupla é imutável;
- mas um elemento mutável dentro dela ainda pode ser alterado.

Exemplo:

```python
data = ([1, 2], (3, 4))
data[0].append(99)
```

Resultado:

```python
([1, 2, 99], (3, 4))
```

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

### Indexação por chave

```python
person = {"name": "Bruno", "city": "Recife"}
person["name"]   # "Bruno"
```

Pegadinha:

- acessar chave inexistente com `[]` levanta `KeyError`.

### Adicionar e atualizar chaves

```python
person = {"name": "Bruno"}
person["city"] = "Recife"
person["name"] = "Carlos"
```

### Remover chaves

Com `del`:

```python
person = {"name": "Bruno", "city": "Recife"}
del person["city"]
```

Com `pop()`:

```python
person = {"name": "Bruno", "city": "Recife"}
city = person.pop("city")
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

### Funções e métodos básicos de string

#### `len()`

```python
len("Python")   # 6
```

#### `lower()` e `upper()`

```python
"PyThOn".lower()   # "python"
"PyThOn".upper()   # "PYTHON"
```

#### `strip()`

Remove espaços nas pontas.

```python
"  hello  ".strip()   # "hello"
```

#### `find()`

Retorna o índice da primeira ocorrência ou `-1` se não encontrar.

```python
"banana".find("na")   # 2
```

#### `replace()`

```python
"banana".replace("na", "NA")   # "baNANA"
```

#### `split()`

```python
"a,b,c".split(",")   # ["a", "b", "c"]
```

#### `join()`

```python
"-".join(["2026", "05", "04"])   # "2026-05-04"
```

#### `count()`

```python
"banana".count("a")   # 3
```

#### `startswith()` e `endswith()`

```python
"python".startswith("py")   # True
"python".endswith("on")     # True
```

## Pegadinhas de prova

- `list.sort()` retorna `None`.
- `sorted(list)` retorna nova lista.
- `remove()` remove por valor; `del` e `pop()` removem por índice ou chave.
- `index()` levanta `ValueError` se o item não existir.
- slicing exclui o limite final.
- atribuir `b = a` não copia lista; cria alias.
- cópia rasa não duplica estruturas internas mutáveis.
- `[[0] * 3] * 2` compartilha linhas.
- `(1)` não é tupla; `(1,)` é tupla.
- `in` em dicionário verifica chaves, não valores.
- strings e tuplas são imutáveis.
- métodos de string retornam nova string; não alteram a original.

## Perguntas de revisão

### 1. O que é impresso?

```python
numbers = [10, 20, 30, 40]
print(numbers[1:3])
```

Resposta:

```text
[20, 30]
```

### 2. O que é impresso?

```python
a = [1, 2]
b = a
b.append(3)
print(a)
```

Resposta:

```text
[1, 2, 3]
```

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

### 4. Qual é o tipo?

```python
t = (1)
```

Resposta:

- `int`, não `tuple`.

### 5. O que acontece aqui?

```python
student = {"name": "Ana"}
print(student["age"])
```

Resposta:

- levanta `KeyError`.

### 6. O que é impresso?

```python
print("a" in {"a": 1, "b": 2})
print(1 in {"a": 1, "b": 2})
```

Resposta:

```text
True
False
```

## Checklist final

- Sei criar, indexar e fatiar listas.
- Sei quando usar `append()`, `insert()`, `remove()`, `pop()`, `sort()` e `index()`.
- Sei diferenciar `sort()` de `sorted()`.
- Entendo alias, cópia rasa e o problema de listas aninhadas compartilhadas.
- Sei criar e acessar matrizes com listas em listas.
- Sei diferenciar lista e tupla em mutabilidade e sintaxe.
- Lembro da vírgula obrigatória na tupla de um elemento.
- Sei criar, acessar, atualizar e iterar dicionários.
- Sei que `in` em dicionário verifica chaves.
- Sei criar, fatiar e manipular strings sem esquecer da imutabilidade.
