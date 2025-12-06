import testepy_teste
from time import sleep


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
                '''Menu Editar Estoque'''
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


menu_estoque()