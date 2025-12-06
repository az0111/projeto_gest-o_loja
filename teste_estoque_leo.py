#import testepy_teste
import estoque_func
from time import sleep

lista_produtos = estoque_func.inicializa_estoque()


def menu_estoque():
    cont = 1
    cont_1 = 1
    print('Selecione uma opção➡️: ')
    print('''
            [1]Editar Estoque.
            [2]Vizulizar Estoque.
            [3]Retornar ao Menu Principal.
           
          ''')
    opcao_menu_estoque = input('Selecione uma opção do menu➡️:')

    while (True):
        cont-=1
        cont_1 -= 1        
        match opcao_menu_estoque:
            case '1':
                print('''
                      [1]Adicionar produto.
                      [2]Remover produto.
                      [3]Alterar nome do produto.
                      [4]Alterar categoria do produto.
                      [5]Alterar preço do produto.
                      [6]Alterar quantidade de produto.
                      [7]Voltar ao Menu Anterior.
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
                            estoque_func.add_produto(lista_produtos, name,cat,valor,quantidade)
                            print('Seu produto foi adicionado com sucesso!!!')
                            sleep(2)
                            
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
                            if cont>0:
                                break

                            print('Digite o nome do produto que deseja remover')
                            nome_produto = input(' ➡️ ')
                            result = estoque_func.apaga_prod(nome_produto,lista_produtos)
                            if result == True:
                                print('Seu produto foi removido com sucesso')
                                sleep(2)

                            while True:
                                
                                print('Deseja remover mais produtos?(Y)/(N)')
                                op_continue = input(' ➡️ ')
                                
                                if op_continue == 'Y' or op_continue == 'y':
                                    break
                                
                                elif op_continue == 'N' or op_continue == 'n':
                                    cont+=1
                                    break
                                
                                else:
                                    print('Digite uma opção válida')
                            

                            

                        case '3':

                            if cont>0:
                                break    
                            
                            while(True):
                                print('Digite o nome do produto a ser modificado:')
                                nome_produto = input(' ➡️ ')
                                sleep(1)
                                print('Digite o novo nome que deseja ser inserido:')
                                nv_nome_produto = input(' ➡️ ')

                                validacao = estoque_func.altera_nome_produto(nome_produto, nv_nome_produto,lista_produtos)

                                
                                if validacao == True:
                                    print('Sua modificação foi salva com sucesso!!!')
                                    sleep(2)
                                    print('Deseja continuar modificando o nome dos produtos?(Y)/(N):')
                                    op_continue = input(' ➡️ ')
                                    while (True):
                                        if op_continue == 'Y' or op_continue == 'y':
                                            break
                                        elif op_continue == 'N' or op_continue == 'n':
                                            cont+=1
                                            break

                                        else:
                                            print('Opção inválida!. Tente novamente!')
                            
                                else:
                                    print('''O nome do produto que deseja ser modificado não foi encontrado.
                                            Tente novamente ''')
                                    break
                        case '4':
                            if cont>0:
                                break

                            
                            print('Digite o produto que deseja alterar')
                            nome_produto = input(' ➡️ ')
                            sleep(1)
                            print('Digite a nova categoria')
                            nome_cat = input(' ➡️ ' )
                            result = estoque_func.altera_categoria_produto(nome_produto,nome_cat,lista_produtos)
                                
                            if result == True:
                                print('Categoria alterada com sucesso')
                                sleep(2)

                            while(True):
                                if op_continue == 'Y' or op_continue == 'y':
                                    break

                                elif op_continue == 'N' or op_continue == 'n':
                                    cont+=1
                                    break

                                else:
                                    print('Opção inválida!. Tente novamente!')
                            
                            
                        case '5':
                            if cont>0:
                                break
                            
                            print('Digite o produto que deseja alterar')
                            nome_produto = input(' ➡️ ')
                            sleep(1)
                            print('Digite o novo preço do produto')
                            preco_produto = input(' ➡️ ')
                            result = estoque_func.alterar_preco_produto(nome_produto,preco_produto,lista_produtos)
                            
                            if result == True:
                                sleep(2)
                                print('Preço alterado com sucesso')

                            while(True):
                                if op_continue == 'Y' or op_continue == 'y':
                                    break

                                elif op_continue == 'N' or op_continue == 'n':
                                    cont+=1
                                    break

                                else:
                                    print('Opção inválida!. Tente novamente!')
                            
                        case '6':
                            if cont>0:
                                break

                            print('Digite nome do produto para alteração')
                            nome_produto = input(' ➡️ ')
                            sleep(1)
                            print('Digite nome do produto para alteração')
                            quant_prod = input(' ➡️ ')
                            result = estoque_func.altera_estoque_produto(nome_produto,quant_prod,lista_produtos)
                            
                            if result == True:
                                sleep(2)
                                print('Quantidade alterada com sucesso')

                            while(True):
                                if op_continue == 'Y' or op_continue == 'y':
                                    break

                                elif op_continue == 'N' or op_continue == 'n':
                                    cont+=1
                                    break

                                else:
                                    print('Opção inválida!. Tente novamente!') 

                        case '7':
                            break
                        
                        case _:
                            print('Opção inválida! Tente novamente!')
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
                    ...

                case '2':
                    menu_estoque()

                case '3': 
                   ...
                    
                case _:
                    print('Opção invalida, tente novamente')