def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

def porcentagem(a, b):
    return (a / 100) * b

def quadrado(a):
    return a ** 2

def raiz(a):
    return a ** 0.5


# Conversões

def decimal_binario(n):
    return bin(n)[2:]

def binario_decimal(n):
    return int(n, 2)

def decimal_octal(n):
    return oct(n)[2:]

def octal_decimal(n):
    return int(n, 8)

def decimal_hexadecimal(n):
    return hex(n)[2:].upper()

def hexadecimal_decimal(n):
    return int(n, 16)

def hexadecimal_binario(n):
    decimal = int(n, 16)
    return bin(decimal)[2:]

def binario_hexadecimal(n):
    decimal = int(n, 2)
    return hex(decimal)[2:].upper()

def hexadecimal_octal(n):
    decimal = int(n, 16)
    return oct(decimal)[2:]

def octal_hexadecimal(n):
    decimal = int(n, 8)
    return hex(decimal)[2:].upper()