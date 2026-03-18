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


