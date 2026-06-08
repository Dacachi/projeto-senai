lista_produtos = []

while True:
    print("--- CONFEITARIA ---")
    print("1. Cadastrar")
    print("2. Listar")
    
    opcao = input("Escolha uma opção: ")
    
    match int(opcao): 
        
        case 1: 
            
            nome_input = input("Digite o nome do produto: ")
            valor_input = input("Digite o valor numérico: ")
            
            novo_produto = {
                "nome": nome_input,
                "valor": valor_input
            }
            
            lista_produtos.append(novo_produto)
            print("Item cadastrado com sucesso!")