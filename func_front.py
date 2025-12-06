import estoque_func
import t

def menu_clientes():

    print("Escolha uma das opções:")
    print('''
            [1] Cadastro de cliente
            [2] Editar cliente
            [3] Dados de cliente
            [4] Deletar cliente       
        
 
          ''')

    while (True):
            opcao_menu_cliente = input('Escolha uma opção➡️: ')
            match opcao_menu_cliente:
                case '1': 
                    criar_cliente()
                    ...   
                case '2':                
                    editar_cliente()
                    ...  
                case '3':             
                    ler_cliente()
                    ...
                case '4':               
                    deletar_cliente()
                    ...
                case '5':               
                    retorno_cliente()
                    ...                
            

                        
##Função do menu principal para acessar clientes
def menu_pedidos():
    print('Selecione uma opção➡️: ')
    print('''
            [1]Efetuar pedido.
            [2]Editar pedido.
            [3]Relatório de pedidos.
          ''')
    while (True):
        menu_pedidos = input('Selecione uma opção➡️:')
        match menu_pedidos:
            case '1':
                cadastro_pedido()
            case '2':
                editar_pedido()
            case '3':
                relatorio_pedido()
            case _:
                print('Opção invalida, tente novamente.')
                            


def menu_estoque():
    cont = 1
    print('Selecione uma opção➡️: ')
    print('''
            [1]Editar Estoque.
            [2]Vizulizar Estoque.
            [3]Retornar ao Menu Principal.
           
          ''')
    opcao_menu_estoque = input('Selecione uma opção do menu➡️:')

    while (True):
        cont-=1
        match opcao_menu_estoque:
            case '1':
                print('''
                      [1]Adicionar produto.
                      [2]Alterar nome do produto.
                      [3]Alterar categoria do produto.
                      [4]Alterar preço do produto.
                      [5]Alterar quantidade de produto.
                      [6]Voltar ao Menu Anterior.
                      ''')
               
                opcao_editar_estoque = input('Selecione uma opção➡️:')        
                while True:
                   
                    match opcao_editar_estoque:
                        
                        case '1':
                            if cont>0:
                                break
                            name = input('Digite um nome: ')
                            cat = input('Digite uma categoria: ')
                            valor = float(input('Digite um valor: '))
                            quantidade = int(input('Digite a quantidade: '))
                            testepy_teste.add_produto(name,cat,valor,quantidade)
                            print('Seu produto foi adicionado com sucesso!!!')
                            sleep(1)
                            
                            while True:

                                print('Deseja adicionar mais produtos?(Y)/(N)')
                                op_continue = input(' ➡️ ')

                                if op_continue == 'Y' or op_continue == 'y':
                                    break    

                                elif op_continue == 'N' or op_continue == 'n':
                                    cont+=1
                                    break                       
                                    
                                else:
                                    print('Digite uma opção válida')                           

                        case '2':
                            break
                        case '2':
                            id = int(input('Digite o ID do produto'))
                            print(f'O nome atual é {estoque_func.lista_estoque[id]['nome']}')                                               
                            name = input('Digite o novo nome: ')
                            estoque_func.altera_nome_produto(id,name)
                        case '3':
                            id = int(input('Digite o ID do produto'))  
                            print(f'A categoria atual é {estoque_func.lista_estoque[id]['categoria']}')                                             
                            cat = input('Digite a nova categoria: ')
                            estoque_func.altera_categoria_produto(id,cat)
                        case '4':
                            id = int(input('Digite o ID do produto')) 
                            print(f'A preço atual é {estoque_func.lista_estoque[id]['preço']}')                                              
                            preco = input('Digite a nova categoria: ')
                            estoque_func.altera_preço_produto(id,preco)
                        case '5':
                            estoque_func.altera_qtdade_produto()
                            id = int(input('Digite o ID do produto')) 
                            print(f'A quantidade atual é {estoque_func.lista_estoque[id]['quantidade']}')
                            quanti = int(input('Digite a quantidade atual: '))
                        case '6':
                            break
                        case _:
                            print('Opção invalida, tente novamente.')


            case '2':  
                estoque_func.list_all_prod()  
           
                print(''' 
                      [1] Visualisar Estoque
                      [2] Pesquisar Estoque
                      [3] Voltar ao Menu Principal
''')
                opcao_visualisar_estoque = input('Selecione uma opção do menu➡️:')
                                            
                while True:
                    match opcao_visualisar_estoque:
                        case '1':
                            estoque_func.list_all(lista_produtos)
                        case '2':
                            nome_produto = input('Digite o Nome do Produto')
                            estoque_func.pesquisa_produto(nome_produto, lista_produtos)
                        case '3':
                            break     
                 
                
            case '3':
                break  

def menu_principal():
    print(''' 
    Escolha uma opção:
      [1] Clientes.
      [2] Estoque.
      [3] Vendas.     
    ''')
    while (True):
        opcao_menu = input('Escolha uma opção➡️: ')
        match opcao_menu:
                case '1': 
                    menu_clientes()

                case '2':
                    menu_estoque()

                case '3': 
                    menu_pedidos()
                    
                case _:
                    print('Opção invalida, tente novamente')
                
                    
                    



menu_estoque()