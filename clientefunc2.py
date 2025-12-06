def altera_preço_produto(pesquisa_in: str,preço: float, lista_alteração: list):
     carregar_temp_estoque()
     id = pesquisa(pesquisa_in)
     lista_alteração[id]['preço']= preço
     salva_temp_estoque(lista_alteração)
     


def altera_estoque_produto(pesquisa_in: str,estoque: int, lista_alteração: list):
     carregar_temp_estoque()
     
     id = pesquisa(pesquisa_in)
     lista_alteração[id]['estoque']= estoque
     salva_temp_estoque(lista_alteração)

def apaga_prod(pesquisa_in: str, lista_pesquisa: list)-> bool:
    carregar_temp_estoque()
    id = pesquisa(pesquisa_in)
    lista_pesquisa.pop(id)
    salva_temp_estoque(lista_pesquisa)
    return True



def list_all(lista: list):
    id = 0
    for item in lista:
        print(f'{id:item}')
        id += 1
