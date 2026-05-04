# Bloco 1 - Computer Programming and Python Fundamentals

## Escopo do bloco

Este bloco cobre os fundamentos da linguagem e o modelo mental mínimo para não errar questões "simples" por detalhes semânticos. Para alguém pleno, pense neste bloco como uma revisão de runtime, sintaxe, tipos primitivos, operadores e I/O básico do Python.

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

- começam com letra maiúscula;
- `true` e `false` estão errados.

#### Integers

Inteiros não têm parte decimal.

```python
0
7
-15
1000000
```

#### Floating-point numbers

Floats representam números com ponto decimal.

```python
3.14
-0.5
2.0
```

Em Python, o separador decimal é ponto, não vírgula.

Errado:

```python
3,14
```

Isso não cria um float. Em muitos contextos, cria uma tupla de dois inteiros.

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

#### Decimal

Base 10. É a forma padrão.

```python
42
255
```

#### Binary

Prefixo `0b` ou `0B`.

```python
0b1010  # 10 em decimal
```

#### Octal

Prefixo `0o` ou `0O`.

```python
0o10  # 8 em decimal
```

#### Hexadecimal

Prefixo `0x` ou `0X`.

```python
0x10  # 16 em decimal
0xFF  # 255 em decimal
```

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

Pegadinha clássica: mesmo quando o resultado "parece inteiro", o tipo é `float`.

#### Módulo `%`

Retorna o resto da divisão.

```python
5 % 2   # 1
10 % 3  # 1
```

Útil para:

- paridade;
- ciclos;
- aritmética modular.

#### Divisão inteira `//`

Retorna o quociente arredondado para baixo.

```python
5 // 2   # 2
5 // 2.0 # 2.0
```

Pegadinha importante com negativos:

```python
-5 // 2  # -3
```

Não é truncamento para zero. É `floor`.

#### Exponenciação `**`

```python
2 ** 3   # 8
```

Associatividade importante:

```python
2 ** 3 ** 2  # 512
```

Isso significa:

```python
2 ** (3 ** 2)
```

### Operadores de string

#### Concatenação `+`

```python
"Py" + "thon"  # "Python"
```

#### Repetição `*`

```python
"ha" * 3   # "hahaha"
3 * "ha"   # "hahaha"
```

Pegadinha:

```python
"2" * 5  # "22222"
```

Isso não produz `10`.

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

### Prioridade e binding

Regra prática para prova:

1. parênteses;
2. exponenciação `**`;
3. unários `+`, `-`, `~`;
4. `*`, `/`, `//`, `%`;
5. `+`, `-`;
6. shifts `<<`, `>>`;
7. bitwise `&`;
8. bitwise `^`;
9. bitwise `|`;
10. relacionais e comparações;
11. booleano `not`;
12. booleano `and`;
13. booleano `or`.

Pegadinhas:

```python
2 + 3 * 4      # 14
(2 + 3) * 4    # 20
```

```python
-2 ** 2        # -4
(-2) ** 2      # 4
```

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

Pegadinha: em Python, isso não é "inverter bits e pronto" como muitos memorizam superficialmente. Para inteiros com sinal, `~x == -(x + 1)`.

#### Shift left `<<`

```python
5 << 1   # 10
```

#### Shift right `>>`

```python
5 >> 1   # 2
```

### Operadores booleanos

#### not

Inverte um valor booleano.

```python
not True   # False
```

#### and

Verdadeiro somente se ambos forem verdadeiros.

```python
True and True    # True
True and False   # False
```

#### or

Verdadeiro se pelo menos um for verdadeiro.

```python
True or False    # True
```

### Expressões booleanas

Uma expressão booleana é qualquer expressão que resulta em `True` ou `False`.

```python
age >= 18
score > 90 and approved
```

### Operadores relacionais

```python
==  # igual
!=  # diferente
>   # maior que
>=  # maior ou igual
<   # menor que
<=  # menor ou igual
```

Exemplos:

```python
3 == 3   # True
3 != 4   # True
5 < 2    # False
```

Pegadinha:

```python
1 == 1.0   # True
```

O valor compara como igual, mesmo com tipos diferentes.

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

- `input()` sempre devolve string.
- `/` sempre devolve float.
- `//` usa `floor`, inclusive com negativos.
- `**` é associativo da direita para a esquerda.
- `-2 ** 2` não significa `(-2) ** 2`.
- `"3" * 2` funciona; `"3" + 2` gera erro de tipo.
- `True` e `False` usam maiúscula inicial.
- `3,14` não é float decimal em Python.
- `int()` trunca; não arredonda.
- floats têm imprecisão representacional.

## Perguntas de revisão

### 1. O que é impresso?

```python
print(2 ** 3 ** 2)
```

Resposta:

```text
512
```

Porque a avaliação é `2 ** (3 ** 2)`.

### 2. O que é impresso?

```python
print(-2 ** 2)
```

Resposta:

```text
-4
```

### 3. O que é impresso?

```python
print("2" * 3 + "4")
```

Resposta:

```text
2224
```

### 4. O que é impresso?

```python
print(5 // 2, 5 / 2)
```

Resposta:

```text
2 2.5
```

### 5. O que acontece aqui?

```python
print(int("3.14"))
```

Resposta:

- levanta `ValueError`.

## Checklist final

- Sei diferenciar lexis, syntax e semantics.
- Entendo a diferença prática entre interpretar e compilar.
- Sei identificar keywords, instruções, blocos e indentação.
- Sei usar literais numéricos, strings, booleanos e notação científica.
- Sei ler números em binário, octal, decimal e hexadecimal.
- Sei as regras de identificadores e o essencial da PEP 8.
- Domino operadores aritméticos, relacionais, booleanos e bitwise.
- Lembro das pegadinhas de precedência e associatividade.
- Sei por que floats podem falhar em igualdade exata.
- Sei usar `print()`, `input()`, `sep=`, `end=`, `int()` e `float()`.
