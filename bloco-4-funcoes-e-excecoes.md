# Bloco 4 - Functions and Exceptions

## Escopo do bloco

Este bloco fecha a base do PCEP com dois temas que têm bastante densidade conceitual:

- decomposição de código em funções;
- tratamento correto de falhas usando exceções.

Para alguém com experiência profissional, o valor aqui está menos em "o que é uma função" e mais em entender os comportamentos específicos do Python que o exame usa como armadilha: `None` implícito, ordem de argumentos, escopo local/global, geradores preguiçosos e a hierarquia de exceções.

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

### Invocação de função

```python
greet()
```

Função é executada apenas quando chamada.

### Parâmetros e retorno

```python
def add(a, b):
    return a + b

result = add(2, 3)
```

### `return`

`return` encerra a função e devolve um valor ao chamador.

```python
def square(x):
    return x * x
```

Sem `return`, a função devolve `None`.

```python
def show(x):
    print(x)
```

```python
value = show(10)
print(value)
```

Saída:

```text
10
None
```

### `None`

`None` representa ausência de valor.

Exemplos:

- retorno implícito de função sem `return`;
- valor sentinela;
- inicialização de variável sem valor útil ainda.

```python
result = None
```

### Geradores

Uma função que usa `yield` é uma função geradora.

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1
```

Chamada:

```python
gen = countdown(3)
```

Aqui, `gen` não é uma lista. É um gerador.

Consumindo:

```python
for value in gen:
    print(value)
```

Saída:

```text
3
2
1
```

Ponto central:

- `return` entrega um valor final e encerra;
- `yield` entrega um valor por vez e preserva estado para continuar depois.

### Recursão

Recursão é quando a função chama a si mesma.

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

Toda recursão correta precisa de:

- caso base;
- passo recursivo que progride para o caso base.

Sem caso base, ocorre recursão infinita até erro de profundidade.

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
power(base=2, 3)
```

### Valores padrão

```python
def greet(name="world"):
    return "Hello, " + name
```

```python
greet()         # "Hello, world"
greet("Ana")    # "Hello, Ana"
```

### Pegadinha importante: default mutável

```python
def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket
```

```python
print(add_item(1))
print(add_item(2))
```

Saída:

```text
[1]
[1, 2]
```

Porque o valor padrão é avaliado uma vez, na definição da função, e reutilizado nas chamadas seguintes.

Forma segura:

```python
def add_item(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
```

Mesmo que essa nuance não apareça em toda prova PCEP, ela é uma armadilha importante de Python.

### Escopo de nomes

Escopo local:

```python
def f():
    x = 10
    print(x)
```

Aqui, `x` existe apenas dentro da função.

Escopo global:

```python
x = 10

def f():
    print(x)
```

Aqui, a função lê o nome global `x`.

### Name hiding ou shadowing

Um nome local pode esconder um nome global com o mesmo identificador.

```python
x = 10

def f():
    x = 20
    print(x)

f()
print(x)
```

Saída:

```text
20
10
```

### `global`

Use `global` quando quiser reatribuir um nome global dentro da função.

```python
counter = 0

def increment():
    global counter
    counter += 1
```

Sem `global`, a tentativa de reatribuir cria contexto local e gera erro se você tentar ler antes da atribuição.

## 4.3 Hierarquia embutida de exceções

### Visão geral

Em Python, exceções são classes organizadas hierarquicamente.

Árvore simplificada relevante para o PCEP:

```text
BaseException
|- SystemExit
|- KeyboardInterrupt
|- Exception
   |- ArithmeticError
   |- LookupError
   |  |- IndexError
   |  |- KeyError
   |- TypeError
   |- ValueError
```

### `BaseException`

É a raiz da hierarquia de exceções embutidas.

Normalmente, você não captura `BaseException` em código comum, porque isso também intercepta eventos como encerramento do programa e interrupção por teclado.

### `Exception`

É a base da maioria das exceções de aplicação e de runtime comum.

Em código geral, quando você vê:

```python
except Exception:
    ...
```

está capturando a maioria dos erros usuais, mas não todos os eventos especiais.

### `SystemExit`

Sinaliza término intencional do interpretador.

### `KeyboardInterrupt`

Ocorre quando o usuário interrompe a execução, por exemplo com `Ctrl+C`.

### Exceções abstratas

No contexto do exame, "abstract exceptions" significa classes-base mais genéricas que agrupam famílias de erro.

Exemplos:

- `ArithmeticError`
- `LookupError`

Elas representam categorias, não apenas erros concretos específicos.

### `ArithmeticError`

Base para erros aritméticos.

Exemplo comum relacionado:

- `ZeroDivisionError`

### `LookupError`

Base para erros de busca/acesso em coleções.

Subclasses cobradas:

- `IndexError`
- `KeyError`

### `IndexError`

Acontece ao acessar índice inválido em sequência.

```python
numbers = [10, 20]
print(numbers[5])
```

### `KeyError`

Acontece ao acessar chave inexistente em dicionário.

```python
data = {"name": "Ana"}
print(data["age"])
```

### `TypeError`

Ocorre quando a operação é aplicada a tipo inadequado.

```python
"2" + 2
```

ou:

```python
len(10)
```

### `ValueError`

O tipo está correto em tese, mas o valor em si é inválido.

```python
int("abc")
```

Resumo mental útil:

- `TypeError`: tipo inadequado;
- `ValueError`: tipo aceitável, conteúdo inválido;
- `IndexError`: índice inválido;
- `KeyError`: chave inexistente.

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

### Ordenação dos ramos `except`

Exceções mais específicas devem vir antes das mais genéricas.

Correto:

```python
try:
    ...
except ValueError:
    ...
except Exception:
    ...
```

Problema conceitual:

```python
try:
    ...
except Exception:
    ...
except ValueError:
    ...
```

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

- função sem `return` devolve `None`.
- `return` encerra a função imediatamente.
- função com `yield` retorna gerador, não lista pronta.
- argumentos posicionais devem vir antes dos nomeados.
- default mutável é reutilizado entre chamadas.
- ler global é diferente de reatribuir global.
- `global` só é necessário para reatribuição do nome global.
- `except Exception` não captura `SystemExit` nem `KeyboardInterrupt`.
- `IndexError` e `KeyError` pertencem à família `LookupError`.
- `TypeError` não é a mesma coisa que `ValueError`.
- ordem dos `except` importa.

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

### 2. O que é impresso?

```python
def power(base, exponent=2):
    return base ** exponent

print(power(3))
print(power(3, 3))
```

Resposta:

```text
9
27
```

### 3. O que é impresso?

```python
def gen():
    yield 1
    yield 2

print(list(gen()))
```

Resposta:

```text
[1, 2]
```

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

### 5. Qual exceção é mais adequada?

```python
int("abc")
```

Resposta:

- `ValueError`

### 6. Qual exceção é mais adequada?

```python
[1, 2][10]
```

Resposta:

- `IndexError`

### 7. Qual exceção é mais adequada?

```python
{"name": "Ana"}["age"]
```

Resposta:

- `KeyError`

## Checklist final

- Sei definir e chamar funções com `def`.
- Sei a diferença entre `return`, `yield` e retorno implícito `None`.
- Sei explicar recursão, caso base e passo recursivo.
- Sei diferenciar parâmetros e argumentos.
- Sei usar argumentos posicionais, nomeados e mistos.
- Sei como funcionam valores padrão e por que default mutável é perigoso.
- Entendo escopo local, global, shadowing e uso de `global`.
- Sei localizar `TypeError`, `ValueError`, `IndexError` e `KeyError` na hierarquia.
- Sei quando usar `try-except` específico e quando faz sentido capturar `Exception`.
- Sei que a exceção propaga até encontrar um handler ou encerrar o programa.
