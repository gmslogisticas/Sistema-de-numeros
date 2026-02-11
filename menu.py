from funcao import par_impar
from funcao import tipo_numero

numeros= []
pares = []
impares = []


while True:
    print("\n=== SISTEMA DE NUMEROS ===")
    print("1 - Adicionar numero")
    print("2 - Mostrar relatorio")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        try:
            numero = int(input("Digite um numero: "))
            numeros.append(numero)
            if numero % 2 == 0:
                pares.append(numero)
            else:
                impares.append(numero)
            print(f"Número: {numero} adicionado com sucesso!")
        except ValueError:
            print("Erro digite um numero valido")
    elif opcao == "2":
        print("\n📊 RELATÓRIO")
        print("Todos os numeros",numeros)
        print("Pares",pares)
        print("Impares",impares)
        print("Quantidade total de numeros",len(numeros))

    elif opcao == "0":
        print("Saindo do programa 👋")
        break

    else:
        print("Opção inválida!")





if __name__ == "__menu__":
    menu()
