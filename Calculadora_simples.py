#Calculadora simples
print("-CALCULADORA-")
print("  by Junio  ")
numero1 = float(input("Digite o primeiro numero: "))
numero2 = float(input("Digite o segundo numero: "))
print("Escolha a operacao:")
print("1 - Soma")
print("2 - Subtracao")
print("3 - Multiplicacao")
print("4 - Divisao")
operacao = input("Digite o numero da operacao: ")

if  operacao == "1":
    resultado = numero1 + numero2
    print("Resultado:", resultado)

elif    operacao == "2":
    resultado = numero1 - numero2
    print("Resultado:", resultado)
    
elif    operacao == "3":
    resultado = numero1 * numero2
    print("Resultado:", resultado)
elif operacao == "4":
    if  numero2 != 0:
        resultado = numero1 / numero2
        print("Resultado:", resultado)
    else:   print("nao eh possivel dividir por zero!")
else:   print("operacao invalida")
print("Obrigado por testar XD")