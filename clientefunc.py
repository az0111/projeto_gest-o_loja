from db_clientes import salva_temp_clientes
from time import sleep

# def add_cliente(lista: list, nome: str,documento:str,telefone:str,email:str,endereço:str) -> bool:
#     lista.append({'nome':nome.title(), 'documento': documento, 'telefone':telefone,'email':email, 'endereço':endereço})
#     salva_temp_clientes(lista)

#     return True

def add_cliente(lista: list, nome: str, categoria: str, preço: float, estoque: int) -> bool:
    try:
        lista.append({'nome':nome.title(), 'categoria': categoria.title(), 'preço':preço,'estoque':estoque})
        salva_temp_clientes(lista)
        return True
    except:
        return False


# def pesquisa_cliente (pesquisa_inp: str, lista_de_pesquisa: list) ->int:
#     id = 0
#     items_encontrados = []
#     for prod in lista_de_pesquisa:
#         for key,value in prod.items():
#             if pesquisa_inp.lower() in str(value).lower:
#                 items_encontrados.append({id:prod})
#         id += 1
#     for bunito in items_encontrados:
#         print(bunito)
#     # print(items_encontrados)
#     return int(input('Escreva o ID do cliente escolhido! --> '))

def pesquisa_cliente(pesquisa_inp: str, lista_de_pesquisa: list) ->int:
    id = 0
    items_encontrados = []
    try:
        for prod in lista_de_pesquisa:
            for key,value in prod.items():
                if pesquisa_inp.lower() in str(value).lower():
                    items_encontrados.append({id:prod})
                
            id += 1
        if len(items_encontrados) == 0:
            raise  
        for bunito in items_encontrados:
            print(bunito)
        # print(items_encontrados)
        return int(input('Escreva o ID do cliente escolhido! --> ')), True
    except: 
        return False

# def altera_nome_produto(pesquisa_in: str,nome: str, lista_alteração: list):
#      id = pesquisa_cliente(pesquisa_in)
#      lista_alteração[id]['nome']= nome.title()
#      salva_temp_clientes(lista_alteração)

def altera_nome_cliente(pesquisa_in: str,nome: str, lista_alteracao: list):
     id = pesquisa_cliente(pesquisa_in,lista_alteracao)
     lista_alteracao[id[0]]['nome']= nome.title()
     salva_temp_clientes(lista_alteracao)
     
     return print(id)

# def altera_nome_produto(pesquisa_in: str,documento: str, lista_alteração: list):
#      id = pesquisa_cliente(pesquisa_in)
#      lista_alteração[id]['documento']= documento
#      salva_temp_clientes(lista_alteração)

def altera_documento_do_cliente(pesquisa_in: str,documento: str, lista_alteracao: list):
     id = pesquisa_cliente(pesquisa_in,lista_alteracao)
     lista_alteracao[id[0]]['documento']= documento.title()
     salva_temp_clientes(lista_alteracao)


# def altera_telefone_cliente(pesquisa_in: str,telefone: str, lista_alteração: list):
#      id = pesquisa_cliente(pesquisa_in)
#      lista_alteração[id]['telefone']= telefone
#      salva_temp_clientes(lista_alteração)
     
def altera_telefone_cliente(pesquisa_in: str,telefone: str, lista_alteracao: list):
     id = pesquisa_cliente(pesquisa_in,lista_alteracao)
     lista_alteracao[id[0]]['telefone']= telefone.title()
     salva_temp_clientes(lista_alteracao)

# def altera_email_cliente (pesquisa_in: str, email:str, lista_alteração: list): 
#      id = pesquisa_cliente(pesquisa_in)
#      lista_alteração[id]['endereço']= email
#      salva_temp_clientes(lista_alteração)

def altera_email_cliente(pesquisa_in: str,email: str, lista_alteracao: list):
     id = pesquisa_cliente(pesquisa_in,lista_alteracao)
     lista_alteracao[id[0]]['email']= email.title()
     salva_temp_clientes(lista_alteracao)

# def altera_endereço_cliente (pesquisa_in: str, endereço:str, lista_alteração: list): 
#      id = pesquisa_cliente(pesquisa_in)
#      lista_alteração[id]['endereço']= endereço
#      salva_temp_clientes(lista_alteração)

def altera_endereço_cliente(pesquisa_in: str,endereço: str, lista_alteracao: list):
     id = pesquisa_cliente(pesquisa_in,lista_alteracao)
     lista_alteracao[id[0]]['endereço']= endereço.title()
     salva_temp_clientes(lista_alteracao)

# def apaga_cliente(pesquisa_in: str, lista_pesquisa: list)-> bool:
#     id = pesquisa_cliente(pesquisa_in)
#     lista_pesquisa.pop(id)
#     salva_temp_clientes(lista_pesquisa)
#     return True

def apaga_cliente(pesquisa_in: str, lista_pesquisa: list)-> bool:
    id = pesquisa_cliente(pesquisa_in,lista_pesquisa)
    lista_pesquisa.pop(id)
    salva_temp_clientes(lista_pesquisa)
    return True




def list_all(lista: list):
    id = 0
    for item in lista:
        print(f'{id}:{item}')
        id += 1

