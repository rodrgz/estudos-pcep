# Bloco 2 - Control Flow: Conditional Blocks and Loops

## Escopo do bloco

Este bloco trata de desvio de fluxo e iteração — **é o bloco de maior peso no exame PCEP-30-02: 29% (~9 de 30 questões)**. Em prova, os erros mais comuns aqui não vêm de desconhecimento de `if` e `for`, mas de rastreamento fino de execução: `range()` vazio ou com passo negativo, `else` em loops que executam **0 vezes**, valor final da variável de controle, `break` saindo apenas do laço mais interno e `continue` criando loop infinito.

Objetivos cobertos:

- PCEP-30-02 2.1 - Decisions and branching with `if`
- PCEP-30-02 2.2 - Iterations with `while`, `for`, `range()` and `in`

## 2.1 Decisões com `if`

### `if`

Executa um bloco apenas se a condição for verdadeira.

```python
age = 20

if age >= 18:
    print("adulto")
```

### `if-else`

Escolhe entre dois fluxos mutuamente exclusivos.

```python
age = 16

if age >= 18:
    print("adulto")
else:
    print("menor")
```

### `if-elif`

Usado quando há múltiplas alternativas.

```python
score = 82

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
```

### `if-elif-else`

Fecha a cadeia com um caso padrão.

```python
score = 61

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("D")
```

### Múltiplos condicionais

Você pode compor expressões com `and`, `or`, `not`.

```python
age = 25
has_id = True

if age >= 18 and has_id:
    print("entrada liberada")
```

Ponto importante:

- `and` exige ambas as condições verdadeiras;
- `or` exige pelo menos uma verdadeira;
- `not` inverte a condição.

Também é válido ter múltiplos `if` independentes:

```python
age = 25
has_id = True

if age >= 18:
    print("maior de idade")

if has_id:
    print("tem documento")
```

Isso é diferente de uma cadeia `if-elif`, em que apenas o primeiro ramo verdadeiro é executado.

### Aninhamento de condicionais

Você pode colocar um `if` dentro de outro.

```python
age = 20
has_ticket = True

if age >= 18:
    if has_ticket:
        print("pode entrar")
    else:
        print("falta ingresso")
else:
    print("idade insuficiente")
```

Em código real, aninhamento profundo costuma ser um cheiro ruim. Em prova, ele aparece para testar leitura de fluxo.

### Ordem das condições e *truthiness* no `if`

Em cadeias `if-elif`, o Python para no **primeiro** ramo verdadeiro. Uma condição mais abrangente colocada cedo demais **sombreia** os ramos seguintes:

```python
score = 95

if score >= 70:       # já é True!
    print("C")
elif score >= 90:     # nunca será alcançado para score >= 70
    print("A")
```

Saída: `C` (não `A`).

Além disso, o `if` aceita qualquer expressão e aplica as regras de *truthiness*:

```python
if "False":
    print("executa!")   # string não vazia é truthy

if []:
    print("não executa")  # lista vazia é falsy
```

> **Pegadinha:** `if "0":` e `if "False":` entram no bloco porque toda string não vazia é *truthy*. Só `""`, `0`, `0.0`, `False`, `None` e coleções vazias são *falsy*.

## 2.2 Iterações

### `pass`

`pass` é uma instrução vazia. Ela não faz nada.

```python
if True:
    pass
```

Serve para:

- deixar um bloco sintaticamente válido;
- marcar uma implementação futura;
- evitar erro ao montar estrutura incompleta.

Pegadinha:

- `pass` não interrompe loop;
- `pass` não pula iteração;
- `pass` não sai da função.

### `while`

Repete enquanto a condição for verdadeira.

```python
count = 0

while count < 3:
    print(count)
    count += 1
```

Saída:

```text
0
1
2
```

Se a condição nunca se tornar falsa, o loop é infinito.

### `for`

Em Python, `for` itera sobre elementos de uma sequência ou iterável.

```python
for letter in "PCEP":
    print(letter)
```

### `range()`

`range()` retorna um objeto `range` que representa uma sequência de inteiros. O padrão mais comum:

```python
for i in range(5):
    print(i)
```

Saída:

```text
0
1
2
3
4
```

Assinaturas úteis:

```python
range(stop)
range(start, stop)
range(start, stop, step)
```

Exemplos:

```python
for i in range(2, 6):
    print(i)
```

Saída:

```text
2
3
4
5
```

```python
for i in range(10, 0, -2):
    print(i)
```

Saída:

```text
10
8
6
4
2
```

> **Pegadinha:** `range()` gera sequência **vazia** (sem erro!) quando o sentido do passo contradiz `start` e `stop`: `range(1, 1)`, `range(5, 1)` (passo padrão `+1`) e `range(1, 5, -1)` são todos vazios. Já `step = 0` levanta `ValueError` e argumentos `float` (como `range(3.0)`) levantam `TypeError`.

| Chamada | Sequência gerada | Observação |
|---|---|---|
| `range(4)` | `0, 1, 2, 3` | Começa em `0`, exclui `4` |
| `range(2, 6)` | `2, 3, 4, 5` | Passo padrão `+1` |
| `range(5, 0, -2)` | `5, 3, 1` | Exclui `0`, conta regressivo |
| `range(5, 1)` | *(vazio)* | `start > stop` com passo `+1` |
| `range(1, 5, -1)` | *(vazio)* | `start < stop` com passo `-1` |
| `range(0, 5, 0)` | `ValueError` | Passo nunca pode ser zero |

### Operador `in`

`in` verifica pertença e também é usado no `for`.

```python
for item in [10, 20, 30]:
    print(item)
```

```python
if "a" in "cat":
    print("encontrei")
```

### Iterando por sequências

Você pode iterar por:

- strings;
- listas;
- tuplas;
- ranges.

Exemplos:

```python
for n in [1, 2, 3]:
    print(n)
```

```python
for ch in "abc":
    print(ch)
```

### `while-else` e `for-else`

O bloco `else` de um `while` ou `for` executa **sempre que o loop termina sem encontrar um `break`** — inclusive se o corpo do loop **não executar nenhuma vez**!

```diagram
loop-else
```

```python
n = 3

while n > 0:
    print(n)
    n -= 1
else:
    print("fim normal")
```

Exemplo clássico de busca com `for-else`:

```python
target = 7
numbers = [2, 4, 6, 8]

for number in numbers:
    if number == target:
        print("achei")
        break
else:
    print("não achei")   # executa porque não houve break
```

> **Pegadinha nº 1 do PCEP (0 iterações):** se a condição inicial do `while` já for `False`, ou se o iterável do `for` estiver vazio, **o `else` AINDA EXECUTA**, porque nenhum `break` interrompeu o laço!

```python
i = 10
while i < 5:
    print("corpo")
else:
    print("else rodou com 0 iterações!")   # IMPRESSO

for x in []:
    print("corpo")
else:
    print("for vazio também roda else!")   # IMPRESSO
```

### Valor da variável de controle após o loop

Em Python, a variável do `for` continua existindo no escopo após o término do laço com o **último valor atribuído**:

```python
for i in range(3):
    pass
print(i)   # 2 (último valor produzido pelo range)
```

No `while`, a variável termina com o **primeiro valor que tornou a condição falsa**:

```python
i = 0
while i < 3:
    i += 1
print(i)   # 3 (saiu quando i < 3 ficou False)
```

> **Pegadinha:** se um `for` rodar **0 vezes** (ex.: `for i in range(0):`) e `i` não existia antes, acessar `i` depois levanta `NameError`.

### Aninhando loops e condicionais (com teste de mesa)

`break` e `continue` afetam **apenas o laço mais interno** onde aparecem. Para não se perder na prova, faça um **teste de mesa** rápido acompanhando cada variável:

```python
for i in range(3):
    for j in range(3):
        if j == 1:
            break
        print(f"{i}-{j}", end=" ")
```

| `i` (externo) | `j` (interno) | `j == 1`? | Ação | Imprime |
|---:|---:|---|---|---|
| `0` | `0` | Não | executa `print` | `0-0 ` |
| `0` | `1` | **Sim** | `break` sai só do `for j` | — |
| `1` | `0` | Não | executa `print` | `1-0 ` |
| `1` | `1` | **Sim** | `break` sai só do `for j` | — |
| `2` | `0` | Não | executa `print` | `2-0 ` |
| `2` | `1` | **Sim** | `break` sai só do `for j` | — |

Saída final: `0-0 1-0 2-0`. O laço externo `for i` **não** é interrompido pelo `break` interno.

### `break`

Interrompe o loop mais interno imediatamente.

```python
for n in range(10):
    if n == 4:
        break
    print(n)
```

Saída:

```text
0
1
2
3
```

### `continue`

Pula o restante da iteração atual e vai para a próxima.

```python
for n in range(5):
    if n == 2:
        continue
    print(n)
```

Saída:

```text
0
1
3
4
```

## Comparando `pass`, `continue` e `break`

| Instrução | O que faz na iteração atual | Executa resto do bloco? | Próxima iteração ocorre? | Dispara `else` do loop? |
|---|---|---|---|---|
| `pass` | Nada (placeholder sintático) | **Sim** | **Sim** | Sim (se terminar normal) |
| `continue` | Volta ao topo do loop mais interno | **Não** | **Sim** | Sim (se terminar normal) |
| `break` | Encerra o loop mais interno | **Não** | **Não** | **Não** |

```python
for n in range(3):
    if n == 0:
        pass
    if n == 1:
        continue
    if n == 2:
        break
    print(n)
```

Fluxo:

- quando `n == 0`, `pass` não altera nada, então `print(0)` executa;
- quando `n == 1`, `continue` pula o `print`;
- quando `n == 2`, `break` encerra o loop.

## Padrões úteis para prova

### Contador com `while`

```python
i = 0
while i < 5:
    print(i)
    i += 1
```

### Acumulador com `for`

```python
total = 0
for n in range(1, 6):
    total += n
print(total)
```

### Busca com `break` e `else`

```python
items = [3, 8, 11]
target = 8

for item in items:
    if item == target:
        print("encontrado")
        break
else:
    print("não encontrado")
```

## Pegadinhas de prova

- `else` em loop significa **"terminou sem `break`"**, inclusive quando o loop faz **0 iterações** (`while False:` ou `for x in []:`).
- `break` sai apenas do laço **mais interno** (não encerra o laço externo) e **impede** o `else` daquele laço.
- `continue` pula o resto da iteração atual, **não** encerra o loop e **não** impede o `else`.
- `pass` não faz nada; não pula nem interrompe o loop.
- `range(stop)` exclui `stop`; `range(5, 1)` e `range(1, 5, -1)` são **vazios** (sem erro); `step = 0` gera `ValueError`; `float` gera `TypeError`.
- Após `for i in range(3):`, `i` vale `2`; após `while i < 3: i += 1`, `i` vale `3`.
- Usar `continue` antes de incrementar a variável de controle em `while` causa loop infinito.
- Reatribuir a variável do `for` dentro do corpo (`i = 99`) não altera os próximos valores vindos do iterável.
- Em `if-elif`, a primeira condição verdadeira encerra a cadeia; colocar uma condição ampla antes sombreia as seguintes.

## Perguntas de revisão

### 1. O que é impresso?

```python
for i in range(1, 5):
    print(i, end=" ")
```

Resposta:

```text
1 2 3 4
```

**Por quê:** `range(1, 5)` inicia em `1` e exclui o limite final `5`.

### 2. O que é impresso?

```python
for i in range(5, 0, -2):
    print(i, end=" ")
```

Resposta:

```text
5 3 1
```

**Por quê:** começa em `5`, decrementa de `2` em `2` (`5 → 3 → 1`) e para antes de atingir `0` (`-1` já ultrapassou o `stop`).

### 3. O que é impresso?

```python
for i in range(3):
    if i == 1:
        continue
    print(i, end=" ")
else:
    print("done")
```

Resposta:

```text
0 2 done
```

**Por quê:** quando `i == 1`, `continue` pula o `print`, mas o laço termina sem `break` — portanto o `else` executa.

### 4. O que é impresso?

```python
i = 5
while i < 3:
    print("loop")
else:
    print("else:", i)
```

Resposta:

```text
else: 5
```

**Por quê:** a condição `i < 3` já começa `False` (0 iterações). Como não houve `break`, o bloco `else` **executa normalmente**.

**Pegadinha comum:** achar que o `else` só roda se o corpo tiver executado pelo menos uma vez.

### 5. O que é impresso?

```python
i = 0
while i < 3:
    i += 1
    if i == 2:
        break
else:
    print("else")
print(i)
```

Resposta:

```text
2
```

**Por quê:** na 2ª iteração `i` vira `2` e `break` encerra o loop, cancelando o `else`. Em seguida `print(i)` imprime `2`.

### 6. O que é impresso?

```python
count = 0
for i in range(3):
    for j in range(3):
        if i == j:
            break
        count += 1
print(count, i, j)
```

Resposta:

```text
3 2 2
```

**Por quê:** teste de mesa:
- `i = 0`: `j = 0` (`i == j` → `break` imediato; `count = 0`)
- `i = 1`: `j = 0` (`count = 1`), `j = 1` (`break`)
- `i = 2`: `j = 0` (`count = 2`), `j = 1` (`count = 3`), `j = 2` (`break`)
Ao final, `count == 3`, `i == 2` e `j == 2`.

### 7. O que é impresso?

```python
for i in range(3):
    i = 10
print(i)
```

Resposta:

```text
10
```

**Por quê:** reatribuir `i = 10` dentro do loop não altera a sequência do `range(3)` (o loop ainda roda 3 vezes com `0, 1, 2`), mas na última iteração `i` termina valendo `10`.

### 8. Onde está o risco?

```python
i = 0
while i < 5:
    if i == 2:
        continue
    i += 1
```

Resposta:

- **Loop infinito** quando `i == 2`.

**Por quê:** o `continue` salta a linha `i += 1`, fazendo `i` ficar preso em `2` para sempre.

## Checklist final

- Sei escrever fluxos com `if`, `if-else`, `if-elif` e `if-elif-else` sem sombrear condições.
- Sei prever o resultado de *truthiness* dentro de `if` e `while`.
- Sei diferenciar `pass`, `break` e `continue` e seus efeitos no `else` do loop.
- Sei prever sequências de `range()` com passo positivo, negativo e casos vazios (`range(5, 1)`).
- Sei que `while-else` e `for-else` executam mesmo com **0 iterações** (só não rodam com `break`).
- Sei rastrear loops aninhados com `break`/`continue` usando teste de mesa.
- Sei o valor da variável de controle após o término de um `for` e de um `while`.
- Sei identificar riscos de loop infinito com `while` e `continue`.
