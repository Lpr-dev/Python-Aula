estoque = {}

def adicionar_produto():
    nome = input("Nome do produto: ").lower()
    try:
        quantidade = int(input("Quantidade de produto: "))
        preco = float(input("Preço: "))

        estoque[nome] = {
            "quantidade": quantidade,
            "preco": preco
        }
        # Corrigido: Indentação do print
        print(f"Produto '{nome}' adicionado com sucesso!")

    except ValueError:
        print("Erro: digite valores numéricos válidos")

def listar_produto():
    if not estoque:
        print("Estoque vazio")
        return

    print("\nLista de produtos:")
    # Corrigido: O print estava dentro da função mas sem o loop fechado corretamente
    for nome, dados in sorted(estoque.items(), key=lambda item: item[0]):
        print(f"{nome}: {dados['quantidade']} unidades - R$ {dados['preco']:.2f}")

def remover_produto():
    nome = input("Nome do produto a remover: ").lower()
    if nome in estoque:
        del estoque[nome]
        print("Produto removido com sucesso!")
    else:
        print("Erro: produto não encontrado!")

def atualizar_quantidade():
    nome = input("Nome do produto: ").lower()
    if nome in estoque:
        try:
            nova_qtd = int(input("Nova quantidade de produto: "))
            estoque[nome]["quantidade"] = nova_qtd
            print("Quantidade atualizada com sucesso!")
        except ValueError:
            print("Erro: digite um número válido!")
    else:
        print("Erro: produto não encontrado!")

def menu():
    while True:
        print("\n==== MENU ====")
        print("1. Adicionar produto")
        print("2. Listar produtos")
        print("3. Remover produto")
        print("4. Atualizar quantidade")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_produto()
        elif opcao == "2":
            listar_produto()
        elif opcao == "3":
            remover_produto()
        elif opcao == "4":
            atualizar_quantidade()
        elif opcao == "5":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida!")

# Importante: Chamar a função menu para o programa começar
if __name__ == "__main__":
    menu()