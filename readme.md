# 🧮 Calculadora Python com Histórico e Conversões Numéricas

Este projeto é uma calculadora em Python dividida em dois arquivos:

* `main.py` → controla o funcionamento principal do programa
* `cal.py` → contém funções matemáticas e conversões numéricas

O sistema permite realizar operações matemáticas básicas, operações especiais e conversões entre bases numéricas.  

# 🚀 Funcionalidades

## Operações matemáticas

* Soma (`+`)
* Subtração (`-`)
* Multiplicação (`*`)
* Divisão (`/`)
* Porcentagem (`%`)
* Quadrado (`q`)
* Raiz quadrada (`r`)

## Conversões numéricas (`conv`)

* Decimal para Binário (`db`)
* Binário para Decimal (`bd`)
* Decimal para Octal (`do`)
* Octal para Decimal (`od`)
* Decimal para Hexadecimal (`dh`)
* Hexadecimal para Decimal (`hd`)
* Hexadecimal para Binário (`hb`)
* Binário para Hexadecimal (`bh`)
* Hexadecimal para Octal (`ho`)
* Octal para Hexadecimal (`oh`)

## Outras opções

* Limpar cálculo (`c`)
* Sair do programa (`sair`)

# 📂 Estrutura do Projeto

## main.py

Responsável por:

* Ler os dados digitados pelo usuário
* Escolher a operação
* Exibir o resultado
* Salvar histórico

## cal.py

Contém funções matemáticas:

* `somar(a, b)`
* `subtrair(a, b)`
* `multiplicar(a, b)`
* `dividir(a, b)`
* `porcentagem(a, b)`
* `quadrado(a)`
* `raiz(a)`

E funções de conversão:

* `decimal_binario(n)`
* `binario_decimal(n)`
* `decimal_octal(n)`
* `octal_decimal(n)`
* `decimal_hexadecimal(n)`
* `hexadecimal_decimal(n)` 

# ▶️ Como executar

Certifique-se de que os dois arquivos estejam na mesma pasta.

Execute:

```bash
python main.py
```

# 💻 Exemplo de uso

## Operação matemática

```text
Digite o primeiro numero: 10
Digite a operação (+, -, *, /, q, r, %, conv, c ou sair): +
Digite o segundo numero: 5
Resultado: 15
```

## Conversão numérica

```text
Digite a operação: conv
Digite (db, bd, do, od, dh, hd, hb, bh, ho, oh): db
Decimal: 10
Resultado: 1010
```

# 📜 Histórico

O programa salva todas as operações realizadas.

Exemplo:

```text
[10, '+', 5, 15]
['db', 10, '1010']
```

# 🧠 Conceitos usados no projeto

* `while`
* `if / elif / else`
* `def`
* `import`
* listas
* histórico de operações
* conversão entre bases numéricas

# 🔧 Melhorias futuras

* Tratar divisão por zero
* Melhorar visual do histórico
* Criar menu numérico
* Salvar histórico em arquivo

# 👨‍💻 Autor

Projeto desenvolvido para prática de lógica de programação em Python 🚀

