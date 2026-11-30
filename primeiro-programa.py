#Aula - UC Programação de Aplicativos

# Mensagem de boas-vindas
print("=== Meu Primeiro Programa ===")

# Variável com uma mensagem
mensagem = "Olá, Mundo!"
numero = 10
print(mensagem,numero)

# Solicitando o nome do usuário
nome = input("Digite o seu nome: ")

# Exibindo saudação personalizada
print("Bem-vindo(a),", nome, "! Vamos continuar \n\n barra n para saltar uma linha \n")
print("Você acabou de escrever seu primeiro programa Python!")


#Calculadora simples
print("\n--- Calculadora Básica ---")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2

print(f"Soma: {num1} + {num2} = {soma}")
print(f"subtração: {num1} - {num2} = {subtracao}")
print(f"Multiplicação: {num1} * {num2} = {multiplicacao}")
print(f"divisão: {num1} / {num2}")
 