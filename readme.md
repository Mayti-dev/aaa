# 🧮 Calculadora com Histórico em Python

Este projeto é uma calculadora interativa feita em Python que permite realizar diversas operações matemáticas e manter um histórico das contas realizadas.

---

## 🚀 Funcionalidades

- ➕ Soma
- ➖ Subtração
- ✖️ Multiplicação
- ➗ Divisão
- 🟰 Módulo (%)
- 🔢 Quadrado (q)
- 📐 Raiz quadrada (r)
- 🧹 Limpar cálculo (c)
- ❌ Sair do programa (sair)
- 📜 Histórico de operações

---

## 📌 Como funciona

1. O usuário digita o primeiro número.
2. Escolhe uma operação.
3. Dependendo da operação:
   - Pode ser necessário digitar um segundo número.
   - Ou a operação é feita diretamente (como raiz ou quadrado).
4. O resultado é exibido.
5. A operação é salva no histórico.
6. O histórico completo é mostrado na tela.

---

## 🧠 Operadores disponíveis

| Operador | Função |
|----------|--------|
| `+` | Soma |
| `-` | Subtração |
| `*` | Multiplicação |
| `/` | Divisão |
| `%` | Resto da divisão |
| `q` | Elevar ao quadrado |
| `r` | Raiz quadrada |
| `c` | Limpar calculadora |
| `sair` | Encerrar programa |

---

## 💻 Código

```python
historico = []
resultado_atual = None  

while True:
    if resultado_atual is None:

        resultado_atual= float(input("digite o primeiro numero"))
        
    print("resultado_atual:",resultado_atual)
    operador = input("Digite a operação (+, -, *, /, q, r, %, c ou sair): ")

    if operador  == "sair":
        break
    elif operador == "c":
        resultado_atual = None
        print("Calculadora limpa")
        continue
    elif operador == "q":
        resultado_anterior = resultado_atual
        resultado_atual = resultado_atual ** 2
        print("resultado:", resultado_atual)
        operacao = f"{resultado_anterior}² = {resultado_atual}"
        historico.append(operacao)

    elif operador == "r":
        resultado_anterior = resultado_atual
        resultado_atual = resultado_atual **0.5 
        print("Resultado:", resultado_atual)

        operacao = f"√{resultado_anterior} = {resultado_atual}"
        historico.append(operacao)   

    elif operador in ["+", "-", "*", "/", "%"]:
        num2 = float(input("Digite o segundo numero: "))
        resultado_anterior = resultado_atual

    if operador == "+":
        resultado_atual = resultado_atual + num2
    elif operador == "-":
        resultado_atual = resultado_atual - num2
    elif operador == "*":
        resultado_atual = resultado_atual * num2
    elif operador == "/":
        resultado_atual = resultado_atual / num2
    else:
      print("Operador inválido")
      continue

    print("Resultado:", resultado_atual)

    operacao = f"{resultado_anterior} {operador} {num2} = {resultado_atual}"
    historico.append(operacao)

    for item in historico:
        print(item)
