def pesquisa_linear(lista, alvo): # Pesquisa linear
    for i, item in enumerate(lista):
        if item == alvo: # Se o item for igual ao alvo
            return i # Retorna o index
    return -1 # Se não for igual, retorna -1

def main(): # Função principal
    print("Pesquisa Linear em Python\n") # Imprime "Pesquisa Linear em Python"

    # Receber lista do usuário (ex: 1,2,3,4,5)
    entrada = input("Digite uma lista de números separados por vírgula: ") # Recebe a lista
    lista = [int(x.strip()) for x in entrada.split(",")] # Transforma a entrada em uma lista

    alvo = int(input("Digite o valor que deseja buscar na lista: ")) # Recebe o alvo

    resultado = pesquisa_linear(lista, alvo) # Chama a função

    if resultado == -1: # Se o resultado for -1
        print(f"Valor {alvo} não encontrado na lista.") # Imprime
    else:
        print(f"Valor {alvo} encontrado na posição {resultado}.") # Imprime

if __name__ == "__main__": #
    main()
