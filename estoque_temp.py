import estoque_func

def func_front_estoque():

    print("Escolha uma das opções:")
    print('''
            [1] Cadastro de produtos no estoque.
            [2] Editar produtos do estoque
            [3] Deletar produtos do estoque
            [4] Consultar produtos do estoque      
            [5] Voltar para o menu principal
        
 
          ''')

    while (True):
           opcao_menu_estoque = input('Escolha uma opção➡️: ')
           
           match opcao_menu_estoque:
                 
               case '1':
                    estoque_func.add_produto()
               case '2':
                    estoque_func.editar_estoque()
               case '3':
                    estoque_func.deletar_estoque()
               case '4':                         
                    estoque_func.view_estoque()  
               case '5':
                     ...
               case _:
                     print('Desculpe, a opção digitada não é valida. Tente outra vez! ') 

# editar_estoque
# view_estoque
# deletar_estoqu
