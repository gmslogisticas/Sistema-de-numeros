from funcao import par_impar

entrada = input("Digite um numero:")

try:
    numero = int(entrada)
    resultado = par_impar(numero)
    print("O Numero:",numero,"é ",resultado)
except ValueError:
    print("Numero invalido")