from db_estoque import *
from time import sleep

lista_estoque = inicializa_estoque()

def add_produto(lista: list, nome: str, categoria: str, preço: float, estoque: int) -> bool:
    try:
        lista.append({'nome':nome.title(), 'categoria': categoria.title(), 'preço':preço,'estoque':estoque})
        salva_temp_estoque(lista)
        return True
    except:
        return False


# def pesquisa (pesquisa_inp: str, lista_de_pesquisa: list) ->int:
#     id = 0
#     items_encontrados = []

#     for prod in lista_de_pesquisa:
#         for key,value in prod.items():
#             if pesquisa_inp.lower() in str(value).lower:
#                 items_encontrados.append({id:prod})
#             # else: 
                    
#                     # return False
#         id += 1
        
#         for bunito in items_encontrados:
#             print(bunito)
#         # print(items_encontrados)
#         return int(input('Escreva o ID do produto escolhido! --> '))
      
#         # return False
        

def pesquisa(pesquisa_inp: str, lista_de_pesquisa: list) ->int:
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
        return int(input('Escreva o ID do produto escolhido! --> ')), True
    except: 
        return False





def altera_nome_produto(pesquisa_in: str,nome: str, lista_alteracao: list):
     id = pesquisa(pesquisa_in,lista_alteracao)
     lista_alteracao[id[0]]['nome']= nome.title()
     salva_temp_estoque(lista_alteracao)
     
     return print(id)

     


def altera_categoria_produto(pesquisa_in: str,categoria: str, lista_alteracao: list):
     id = pesquisa(pesquisa_in,lista_alteracao)
     lista_alteracao[id[0]]['categoria']= categoria.title()
     salva_temp_estoque(lista_alteracao)
     


def altera_preço_produto(pesquisa_in: str,preco: float, lista_alteracao: list):
     id = pesquisa(pesquisa_in,lista_alteracao)
     lista_alteracao[id[0]]['preço']= preco
     salva_temp_estoque(lista_alteracao)
     


def altera_estoque_produto(pesquisa_in: str,estoque: int, lista_alteracao: list):
     id = pesquisa(pesquisa_in,lista_alteracao)
     lista_alteracao[id[0]]['estoque']= estoque
     salva_temp_estoque(lista_alteracao)

def apaga_prod(pesquisa_in: str, lista_pesquisa: list)-> bool:
    id = pesquisa(pesquisa_in,lista_pesquisa)
    indice = id[0]
    lista_pesquisa.pop(indice)
    salva_temp_estoque(lista_pesquisa)
    print(lista_estoque)
    return True



def list_all(lista: list):
    id = 0
    for item in lista:
        print(f'{id}:{item}')
        id += 1

def pesquisa_produto(pesquisa :str, lista_pesquisa: list):
        id = 0
        items_encontrados = []
        try:
            for prod in lista_pesquisa:
                for key,value in prod.items():
                    if pesquisa.lower() in str(value).lower():
                        items_encontrados.append({id:prod})
                    
                id += 1
            if len(items_encontrados) == 0:
                raise  
            for bunito in items_encontrados:
                print(bunito)
        except: 
           return False
 
# for p in db.produtos:
#     print(p['nome'])
# pesquisa = input()
 
# def pesquisa_produto(pesquisa: str) -> int:
#     id = 0
#     items_encontrados = []
#     for produto in db.produtos:
       
#         for key,value in produto.items():
#             if pesquisa in str(value):
#                 items_encontrados.append({id:produto})
#         id += 1
#     print(items_encontrados)
#     return int(input('Escreva o ID do produto escolhido! --> '))
 
# def apaga_prod(pesquisa: str)-> bool:
#     id = pesquisa_produto(pesquisa)
#     db.produtos.pop(id)
#     return True
# def apaga_prod_econo(pesquisa:str)-> tuple:
#     return True, db.produtos.pop(pesquisa_produto(pesquisa))
# #trampo do front
# res = apaga_prod_econo(pesquisa)
# print(f'O produto {res[1]} foi apagado com sucesso.')
# for p in db.produtos:
#  
# 
# 
# 
# 
# 
# 
# 
# 
#    print(p)
# def deletar_estoque():
#       while True:
#         produto_inativo = input('id')
#         confirmação = input('''
#             Tem certeza?       
#             Sim
#             Não    ''') 
#         if confirmação == 'Sim':
#             ...
# add_produto('ovo','alimeento',2.50, 7)
# sleep(1)
# # view_estoque()

# list_all()
# pesquisa_produto('controle', lista_estoque)