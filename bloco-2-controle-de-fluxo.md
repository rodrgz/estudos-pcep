# Bloco 2 - Control Flow: Conditional Blocks and Loops

## Escopo do bloco

Este bloco trata de desvio de fluxo e iteração. Em prova, os erros mais comuns aqui não vêm de desconhecimento de `if` e `for`, mas de detalhes de execução: `range()` exclui o limite final, `else` em loops não é "else do if", `break` só sai do laço mais interno e `continue` pode criar loop infinito.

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

Pegadinhas:

- o valor `stop` nunca é incluído;
- `step` pode ser negativo;
- `step = 0` gera erro;
- `range(1, 1)` é vazio.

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

### `while-else`

O bloco `else` de um `while` executa quando o loop termina normalmente, sem `break`.

```python
n = 3

while n > 0:
    print(n)
    n -= 1
else:
    print("fim normal")
```

### `for-else`

Mesma ideia: o `else` executa se o `for` terminar sem `break`.

Exemplo típico de busca:

```python
target = 7
numbers = [2, 4, 6, 8]

for number in numbers:
    if number == target:
        print("achei")
        break
else:
    print("não achei")
```

Aqui, o `else` roda porque não houve `break`.

Isso é uma pegadinha clássica de certificação.

### Aninhando loops e condicionais

```python
for row in range(3):
    for col in range(2):
        if row == col:
            print(row, col)
```

Para leitura de prova, sempre acompanhe:

1. quantas iterações o laço externo faz;
2. quantas o interno faz para cada iteração externa;
3. em que ponto um `break` ou `continue` altera o fluxo.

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

- `else` em loop significa "sem `break`", não "condição falsa".
- `break` sai apenas do laço mais interno.
- `continue` não encerra o loop.
- `pass` não faz nada.
- `range(stop)` exclui `stop`.
- `range(start, stop, step)` aceita `step` negativo.
- esquecer de atualizar a variável de controle em `while` causa loop infinito.
- usar `continue` antes do incremento em `while` também pode causar loop infinito.
- mudar a variável do `for` dentro do laço não altera a sequência gerada pelo iterável.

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

### 2. O que é impresso?

```python
for i in range(5, 0, -2):
    print(i, end=" ")
```

Resposta:

```text
5 3 1
```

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

O `else` executa porque não houve `break`.

### 4. O que é impresso?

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

O `else` do `while` não executa porque houve `break`.

### 5. Onde está o risco?

```python
i = 0
while i < 5:
    if i == 2:
        continue
    i += 1
```

Resposta:

- loop infinito quando `i == 2`, porque o incremento nunca mais acontece.

## Checklist final

- Sei escrever fluxos com `if`, `if-else`, `if-elif` e `if-elif-else`.
- Sei ler condicionais aninhadas sem me perder na indentação.
- Sei a diferença entre `pass`, `break` e `continue`.
- Sei usar `while`, `for`, `range()` e `in`.
- Sei prever sequências geradas por `range()` com passo positivo e negativo.
- Sei iterar por listas, strings e outras sequências.
- Entendo quando `while-else` e `for-else` executam.
- Sei identificar riscos de loop infinito.
