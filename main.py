from cal import *

historico = []
resultado_atual = None

while True:
    if resultado_atual is None:
        resultado_atual = float(input("Digite o primeiro numero: "))

    print("Resultado atual:", resultado_atual)
    operador = input("Digite a operação (+, -, *, /, q, r, %, conv, c ou sair): ")

    if operador == "sair":
        break

    elif operador == "conv":
        tipo = input("Digite (db, bd, do, od, dh, hd, hb, bh, ho, oh): ")

        if tipo == "db":
            numero = int(input("Decimal: "))
            resultado = decimal_binario(numero)

        elif tipo == "bd":
            numero = input("Binário: ")
            resultado = binario_decimal(numero)

        elif tipo == "do":
            numero = int(input("Decimal: "))
            resultado = decimal_octal(numero)

        elif tipo == "od":
            numero = input("Octal: ")
            resultado = octal_decimal(numero)

        elif tipo == "dh":
            numero = int(input("Decimal: "))
            resultado = decimal_hexadecimal(numero)

        elif tipo == "hd":
            numero = input("Hexadecimal: ")
            resultado = hexadecimal_decimal(numero)

        elif tipo == "hb":
            numero = input("Hexadecimal: ")
            resultado = hexadecimal_binario(numero)

        elif tipo == "bh":
            numero = input("Binário: ")
            resultado = binario_hexadecimal(numero)

        elif tipo == "ho":
            numero = input("Hexadecimal: ")
            resultado = hexadecimal_octal(numero)

        elif tipo == "oh":
            numero = input("Octal: ")
            resultado = octal_hexadecimal(numero)

        else:
            print("Conversão inválida")
            continue

        print("Resultado:", resultado)
        historico.append([tipo, numero, resultado])
        continue

    elif operador == "c":
        resultado_atual = None
        print("Calculadora limpa")
        continue

    elif operador == "q":
        resultado_anterior = resultado_atual
        resultado_atual = quadrado(resultado_atual)
        historico.append([resultado_anterior, "²", resultado_atual])

    elif operador == "r":
        resultado_anterior = resultado_atual
        resultado_atual = raiz(resultado_atual)
        historico.append([resultado_anterior, "√", resultado_atual])

    elif operador in ["+", "-", "*", "/", "%"]:
        num2 = float(input("Digite o segundo numero: "))
        resultado_anterior = resultado_atual

        if operador == "+":
            resultado_atual = somar(resultado_atual, num2)

        elif operador == "-":
            resultado_atual = subtrair(resultado_atual, num2)

        elif operador == "*":
            resultado_atual = multiplicar(resultado_atual, num2)

        elif operador == "/":
            resultado_atual = dividir(resultado_atual, num2)

        elif operador == "%":
            resultado_atual = porcentagem(resultado_atual, num2)

        historico.append([resultado_anterior, operador, num2, resultado_atual])

    else:
        print("Operador inválido")
        continue

    print("Resultado:", resultado_atual)

    print("\nHistórico:")
    for linha in historico:
        print(linha)