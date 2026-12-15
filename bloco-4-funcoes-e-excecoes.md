# Bloco 4 - Functions and Exceptions

## Escopo do bloco

Este bloco fecha a base do PCEP — **é o 2º bloco de maior peso no exame PCEP-30-02: 28% (~8–9 de 30 questões)** — com dois temas de alta densidade conceitual:

- decomposição de código em funções;
- tratamento correto de falhas usando exceções.

Para alguém com experiência profissional, o valor aqui está menos em "o que é uma função" e mais nos comportamentos específicos do Python que o exame usa como armadilha: `None` implícito, ordem de argumentos, mutação vs reatribuição de parâmetro mutável, `UnboundLocalError`, geradores preguiçosos, `except:` padrão e a hierarquia de exceções.

Objetivos cobertos:

- PCEP-30-02 4.1 - Funções e geradores
- PCEP-30-02 4.2 - Parâmetros, argumentos e escopo
- PCEP-30-02 4.3 - Hierarquia de exceções embutidas
- PCEP-30-02 4.4 - Fundamentos de tratamento de exceções

## 4.1 Decompor código usando funções

### Definição de função com `def`

```python
def greet():
    print("hello")
```

### Invocação de função e ordem de definição

```python
greet()
```

A função só é executada quando chamada, **mas precisa já ter sido definida (`def`) antes da chamada** (caso contrário levanta `NameError`). Passar quantidade errada de argumentos levanta `TypeError`.

### Parâmetros e retorno

```python
def add(a, b):
    return a + b

result = add(2, 3)
```

### `return` (valor único, vazio e múltiplos valores)

`return` encerra a função imediatamente e devolve um valor ao chamador:

- `return x`: devolve `x`;
- `return` (vazio): encerra a função cedo e devolve `None`;
- sem `return` (ou chegar ao final): devolve `None` implicitamente;
- `return a, b`: devolve uma **`tuple`** `(a, b)`!

```python
def show(x):
    print(x)

def min_max(nums):
    return min(nums), max(nums)

value = show(10)          # imprime 10; value recebe None
pair = min_max([3, 1, 9]) # (1, 9) -> tuple!
```

> **Pegadinha:** `print(show(10))` imprime **duas linhas**: primeiro `10` (de dentro de `show`), depois `None` (o retorno implícito).

### `None`

`None` representa ausência de valor (`type(None)` é `NoneType`). Compare sempre com `is None` / `is not None`.

### Geradores (`yield`, `next()` e exaustão)

Uma função que contém `yield` é uma função geradora — chamá-la **não executa o corpo imediatamente**, apenas devolve um objeto gerador (*lazy*):

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

gen = countdown(3)
print(next(gen))   # 3
print(list(gen))   # [2, 1] (continua de onde parou!)
print(list(gen))   # [] (gerador já foi exaurido!)
```

> **Pegadinha:** um gerador só pode ser percorrido **uma vez**. Chamar `next(gen)` depois de esgotado levanta `StopIteration`.

### Recursão (com teste de mesa da pilha)

Recursão é quando a função chama a si mesma. Precisa sempre de **caso base** e **passo recursivo** — sem caso base, atinge o limite da pilha e levanta `RecursionError`.

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```

Rastreamento (pilha de chamadas) de `factorial(3)`:

| Chamada | `n <= 1`? | Ação | Retorno ao desempilhar |
|---|---|---|---|
| `factorial(3)` | Não | espera `3 * factorial(2)` | `3 * 2 = 6` |
| `factorial(2)` | Não | espera `2 * factorial(1)` | `2 * 1 = 2` |
| `factorial(1)` | **Sim (base)** | retorna `1` direto | `1` |

## 4.2 Organizar a interação entre a função e seu ambiente

### Parâmetros vs argumentos

- `parâmetros` aparecem na definição da função;
- `argumentos` são os valores passados na chamada.

```python
def add(a, b):   # a e b são parâmetros
    return a + b

add(2, 3)        # 2 e 3 são argumentos
```

### Passagem posicional

Os argumentos são mapeados pela ordem.

```python
def subtract(a, b):
    return a - b

subtract(10, 3)   # 7
```

### Passagem por keyword

Os argumentos são mapeados pelo nome.

```python
subtract(a=10, b=3)   # 7
subtract(b=3, a=10)   # 7
```

### Passagem mista

Você pode misturar, desde que os posicionais venham antes dos nomeados.

```python
def power(base, exponent):
    return base ** exponent

power(2, exponent=3)   # 8
```

Inválido:

```python
power(base=2, 3)     # SyntaxError: positional argument follows keyword argument
power(2, base=3)     # TypeError: power() got multiple values for argument 'base'
```

### Valores padrão (e regra de ordenação na assinatura)

Parâmetros com valor padrão devem vir **depois** dos parâmetros obrigatórios:

```python
def greet(name="world"):
    return "Hello, " + name

greet()         # "Hello, world"
greet("Ana")    # "Hello, Ana"

# Inválido:
# def bad(a=1, b): ...   # SyntaxError: parameter without a default follows parameter with a default
```

### Pegadinha importante: default mutável

```python
def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket

print(add_item(1))   # [1]
print(add_item(2))   # [1, 2] -> reutilizou a mesma lista!
```

> **Pegadinha:** o valor padrão é avaliado **uma única vez**, na definição (`def`), e reutilizado entre chamadas. Use `bucket=None` como sentinela:

```python
def add_item(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
```

### Passagem de mutáveis: mutação in-place vs reatribuição

Esta é uma das questões mais clássicas do PCEP-30-02:

```diagram
scope-mutable
```

```python
def mutate(lst):
    lst.append(99)      # altera o MESMO objeto lista de fora

def rebind(lst):
    lst = [0, 0]        # apenas cria novo binding LOCAL; não altera quem chamou

nums = [1, 2]
mutate(nums)
print(nums)   # [1, 2, 99]

rebind(nums)
print(nums)   # [1, 2, 99] (inalterado!)
```

> **Pegadinha:** reatribuir o parâmetro (`lst = ...`) **nunca** altera a variável do chamador (nem para `int`/`str`, nem para `list`/`dict`). Já chamar um método mutador (`lst.append()`, `d["k"] = v`) **modifica o objeto compartilhado** visível fora da função.

### Escopo local, global, shadowing e `UnboundLocalError`

- **Leitura:** se o nome não é atribuído na função, Python lê do escopo global.
- **Shadowing:** atribuir `x = 20` dentro da função cria uma variável **local** que esconde a global (mesma regra se `x` for um parâmetro `def f(x):`).
- **`UnboundLocalError`:** se uma função tem **qualquer** atribuição para `x` (mesmo depois!), Python trata `x` como local na função inteira — tentar ler antes da atribuição falha!

```python
x = 10

def broken():
    print(x)   # UnboundLocalError! Python viu 'x = 20' abaixo e marcou x como local
    x = 20
```

### Palavra-chave `global`

Use `global` quando quiser **reatribuir** (ou até **criar**) uma variável global dentro da função:

```python
counter = 0

def increment():
    global counter
    counter += 1

def create_global():
    global created
    created = 42   # cria a global mesmo que não existisse antes

increment()
create_global()
print(counter, created)   # 1 42
```

> **Pegadinha:** você **não** precisa de `global` para ler uma variável global nem para chamar `global_list.append(1)` (pois não está reatribuindo o nome `global_list`). Só precisa de `global` para **reatribuir** (`counter = ...` ou `counter += 1`).

## 4.3 Hierarquia embutida de exceções

### Visão geral

Em Python, exceções são classes organizadas em árvore. Capturar uma classe-mãe captura todas as subclasses abaixo dela:

```diagram
exceptions
```

### Tabela de exceções mais cobradas no PCEP-30-02

| Exceção | Superclasse direta | Quando ocorre | Exemplo rápido |
|---|---|---|---|
| `SystemExit` | `BaseException` | Encerramento intencional (`sys.exit()`) | Não capturada por `except Exception` |
| `KeyboardInterrupt` | `BaseException` | Interrupção do usuário (`Ctrl+C`) | Não capturada por `except Exception` |
| `ZeroDivisionError` | `ArithmeticError` | Divisão ou módulo por zero | `10 / 0`, `10 // 0`, `10 % 0` |
| `IndexError` | `LookupError` | Índice fora da faixa em sequência | `[1, 2][5]` |
| `KeyError` | `LookupError` | Chave inexistente em `dict` | `{"a": 1}["b"]` |
| `TypeError` | `Exception` | Operação/argumento de **tipo** incompatível | `"2" + 2`, `len(10)`, `f(1, 2)` errado |
| `ValueError` | `Exception` | Tipo aceitável, mas **conteúdo/valor** inválido | `int("abc")`, `range(0, 5, 0)`, `[1].remove(9)` |
| `NameError` | `Exception` | Nome não definido no escopo | `print(nao_existe)` |
| `AttributeError` | `Exception` | Atributo/método inexistente no objeto | `(1, 2).append(3)` |
| `RecursionError` | `RuntimeError` | Recursão excede limite da pilha | Recursão sem caso base |
| `SyntaxError` | `Exception` | Erro de gramática (antes da execução) | `if x > 0` (sem `:`), `def f(a=1, b):` |

> **Resumo mental rápido:** `TypeError` = tipo errado; `ValueError` = tipo certo, valor inválido; `IndexError` = índice inválido; `KeyError` = chave ausente; `AttributeError` = método não existe nesse tipo (ex.: `.append()` em tupla).

### Exceções abstratas (`ArithmeticError` e `LookupError`)

No exame, "abstract exceptions" refere-se a classes-base que agrupam famílias de erro:

- `ArithmeticError` agrupa `ZeroDivisionError` (e `OverflowError`, `FloatingPointError`);
- `LookupError` agrupa `IndexError` e `KeyError`.

Como `IndexError` herda de `LookupError`, um ramo `except LookupError:` captura tanto `IndexError` quanto `KeyError`.

## 4.4 Fundamentos do tratamento de exceções

### `try-except`

Estrutura básica:

```python
try:
    x = int(input("x: "))
    y = int(input("y: "))
    print(x / y)
except ValueError:
    print("entrada invalida")
except ZeroDivisionError:
    print("não divida por zero")
```

### `try-except Exception`

Captura genérica:

```python
try:
    risky_operation()
except Exception as exc:
    print("erro:", exc)
```

Uso responsável:

- é útil em fronteiras de aplicação;
- não substitui tratamento específico quando você conhece os erros esperados.

### Ordenação dos ramos `except`, tupla de exceções e `except:` padrão

Regras cobradas diretamente no PCEP-30-02:

1. **Apenas o primeiro `except` compatível executa** — coloque sempre as exceções **filhas antes das mães** (`ZeroDivisionError` antes de `ArithmeticError`; `IndexError` antes de `LookupError`; `ValueError` antes de `Exception`).
2. **Múltiplas exceções num único ramo** usam **tupla com parênteses**: `except (ValueError, TypeError):`.
3. **Ramo `except:` sem tipo (*bare/default except*)** captura qualquer exceção (inclusive `BaseException`) e **precisa ser obrigatoriamente o último ramo** — colocá-lo antes de qualquer outro `except` levanta **`SyntaxError`!**

```python
try:
    x = int("abc")
except (ValueError, TypeError):
    print("valor ou tipo inválido")
except LookupError:
    print("erro de acesso")
except:
    print("fallback padrão — sempre por último!")
```

> **Erro clássico:** colocar `except:` antes de `except ValueError:` gera `SyntaxError` antes mesmo de o código executar. Já colocar `except LookupError:` antes de `except IndexError:` não dá erro de sintaxe, mas torna `except IndexError:` **inalcançável** (código morto).

### Visão rápida de `else`, `finally` e `raise`

- `else:` em `try` executa **somente se nenhuma exceção ocorreu** no `try`.
- `finally:` executa **sempre** (com ou sem exceção).
- `raise ValueError("msg")` dispara uma exceção manualmente (e `raise` sozinho dentro de um `except` relança a exceção atual).

O ramo `ValueError` fica sem utilidade prática, porque `Exception` já intercepta antes.

### Propagação por fronteiras de função

Se uma função levanta exceção e não a trata, a exceção sobe para quem chamou.

```python
def parse_age(text):
    return int(text)

def register(age_text):
    age = parse_age(age_text)
    print(age)
```

Se `age_text` for `"abc"`, `parse_age()` levanta `ValueError`, e `register()` também falha se não tratar.

### Delegar responsabilidade

Nem toda função deve capturar erro localmente.

Boa regra:

- trate a exceção onde você consegue decidir o que fazer;
- deixe propagar quando a camada atual não tem contexto suficiente.

Exemplo:

```python
def parse_age(text):
    return int(text)

def show_registration_message(age_text):
    try:
        age = parse_age(age_text)
        print("idade:", age)
    except ValueError:
        print("idade invalida")
```

Aqui, a função de fronteira com o usuário toma a decisão de tratamento.

## Pegadinhas de prova

- Função sem `return` ou com `return` vazio devolve `None`; `return a, b` devolve `tuple`.
- Função com `yield` devolve gerador preguiçoso; depois de consumido uma vez, fica exaurido (`next()` levanta `StopIteration`).
- Chamar função antes do `def` gera `NameError`; número errado de argumentos ou duplicado (`f(1, a=2)`) gera `TypeError`.
- Argumentos posicionais devem vir antes dos nomeados; na assinatura, parâmetros com default devem vir depois dos obrigatórios (`SyntaxError` caso contrário).
- Default mutável (`bucket=[]`) é criado **uma vez** na definição e compartilhado entre chamadas.
- Mutar um parâmetro mutável (`lst.append(1)`) altera o objeto do chamador; reatribuir o parâmetro (`lst = [99]`) cria só um binding local.
- Ler global dentro de uma função que reatribui o mesmo nome sem `global` levanta **`UnboundLocalError`**.
- `global` só é necessário para reatribuir (ou criar) um nome global; não é necessário para ler nem para mutar uma lista global.
- `except Exception` **não** captura `SystemExit` nem `KeyboardInterrupt` (ambas herdam direto de `BaseException`).
- `IndexError` e `KeyError` herdam de `LookupError`; `ZeroDivisionError` herda de `ArithmeticError`.
- `except:` (sem tipo) precisa ser o **último** ramo — senão gera `SyntaxError`.
- `except LookupError:` antes de `except IndexError:` captura o `IndexError` primeiro (ordem importa!).

## Perguntas de revisão

### 1. O que é impresso?

```python
def f():
    print("x")

print(f())
```

Resposta:

```text
x
None
```

**Por quê:** `f()` imprime `"x"` e termina sem `return`, devolvendo `None`. O `print()` externo então imprime esse `None`.

### 2. O que é impresso?

```python
def calc(a, b=2):
    return a + b, a * b

res = calc(3)
print(res, type(res).__name__)
```

Resposta:

```text
(5, 6) tuple
```

**Por quê:** `b` usa o default `2`, e `return a + b, a * b` empacota os dois valores em uma `tuple`.

### 3. O que é impresso?

```python
def gen():
    yield 1
    yield 2

g = gen()
print(list(g), list(g))
```

Resposta:

```text
[1, 2] []
```

**Por quê:** o primeiro `list(g)` consome todos os itens do gerador. Na segunda chamada, `g` já está exaurido e devolve `[]`.

### 4. O que é impresso?

```python
def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket

print(add_item("a"))
print(add_item("b"))
```

Resposta:

```text
['a']
['a', 'b']
```

**Por quê:** a lista default `[]` é criada uma única vez quando `def` é executado, sendo reutilizada nas chamadas seguintes sem o 2º argumento.

### 5. O que é impresso?

```python
def change(a, b):
    a.append(3)
    b = [99]

x = [1, 2]
y = [1, 2]
change(x, y)
print(x, y)
```

Resposta:

```text
[1, 2, 3] [1, 2]
```

**Por quê:** `a.append(3)` muta o objeto compartilhado com `x`, enquanto `b = [99]` apenas reatribui o parâmetro local `b`, deixando `y` intacto.

### 6. O que acontece aqui?

```python
x = 10
def f():
    print(x)
    x = 20

f()
```

Resposta:

- Levanta `UnboundLocalError`.

**Por quê:** como existe `x = 20` dentro de `f()`, Python considera `x` uma variável local em toda a função. Ao tentar executar `print(x)` antes da atribuição, `x` ainda não tem valor local.

### 7. O que é impresso?

```python
try:
    print([1, 2][5])
except LookupError:
    print("lookup")
except IndexError:
    print("index")
```

Resposta:

```text
lookup
```

**Por quê:** `IndexError` é subclasse de `LookupError`. Como o Python testa os `except` de cima para baixo e para no primeiro compatível, `LookupError` captura o erro e `IndexError` nunca é alcançado.

### 8. O que acontece aqui?

```python
try:
    1 / 0
except:
    print("default")
except ZeroDivisionError:
    print("zero")
```

Resposta:

- Levanta `SyntaxError` antes de executar.

**Por quê:** o ramo `except:` sem tipo (default) precisa ser obrigatoriamente o último da estrutura `try-except`.

### 9. Qual exceção ocorre em cada expressão?

```python
int("abc")         # A
"2" + 2            # B
{"name": "Ana"}["age"]  # C
(1, 2).append(3)   # D
```

Resposta:

- **A:** `ValueError` (tipo `str` é válido, mas `"abc"` não representa inteiro).
- **B:** `TypeError` (não é possível somar `str` com `int`).
- **C:** `KeyError` (chave `"age"` não existe no dicionário).
- **D:** `AttributeError` (`tuple` não possui método `.append()`).

## Checklist final

- Sei definir, chamar funções e prever retorno implícito `None`, `return` vazio e retorno de tupla (`return a, b`).
- Entendo geradores (`yield`, `next()`, `StopIteration` e exaustão) e sei rastrear recursão com caso base.
- Sei regras de parâmetros posicionais, nomeados, valores padrão (`SyntaxError` fora de ordem) e default mutável.
- Sei diferenciar mutação in-place de argumento (`lst.append`) de reatribuição local (`lst = [...]`).
- Entendo escopo local/global, shadowing, `UnboundLocalError` e quando `global` é necessário.
- Sei a hierarquia completa de exceções do PCEP (`BaseException`, `Exception`, `ArithmeticError`, `LookupError`, etc.).
- Sei distinguir `TypeError`, `ValueError`, `IndexError`, `KeyError`, `AttributeError`, `NameError` e `SyntaxError`.
- Sei a regra de ordem dos `except` (específicos antes de genéricos, tupla de exceções e `except:` sempre por último).
- Sei como exceções propagam entre funções até encontrar um handler compatível.
