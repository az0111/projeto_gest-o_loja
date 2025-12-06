from time import sleep


def add_produto(nome: str, categoria: str, preço: float, estoque: int) -> bool:
    produtos.append({'nome':nome, 'categoria': categoria, 'preço':preço,'estoque':estoque})

    return True


def pesquisa (pesquisa_inp: str, lista_de_pesquisa: list) ->int:
    id = 0
    items_encontrados = []
    for prod in lista_de_pesquisa:
        for key,value in prod.items():
            if pesquisa_inp.lower() in str(value).lower():
                items_encontrados.append({id:prod})
        id += 1
    for bunito in items_encontrados:
        print(bunito)
    # print(items_encontrados)
    return int(input('Escreva o ID do produto escolhido! --> '))




def pesquisa (pesquisa_inp: str, lista_de_pesquisa: list) ->int:
    id = 0
    items_encontrados = []
    try:
        for prod in lista_de_pesquisa:
            for key,value in prod.items():
                if pesquisa_inp.lower() in str(value).lower:
                    items_encontrados.append({id:prod})
                else: 
                    ...
                    # return False
            id += 1
        for bunito in items_encontrados:
            print(bunito)
        # print(items_encontrados)
        return int(input('Escreva o ID do produto escolhido! --> '))
    except:
        # return False
        ...


def apaga_prod(pesquisa_in: str)-> bool:
    id = pesquisa(pesquisa_in)
    produtos.pop(id)
    
    return True



# def list_all_prod():
#     id = 0
#     print('Id do produto || Nome || Preço || Quantidade no estoque')
#     for id_prod in produtos:
#         print(f'{id} - {id_prod['nome']} ||{id_prod['categoria']} ||  R${id_prod['preço']} || {id_prod['estoque']}  ')
#         id += 1

def list_all(lista: list):
    id = 0
    for item in lista:
        print(f'{id}:{item}')
        id += 1


def altera_nome_produto(pesquisa_in: str,nome: str, lista_alteração: list):
     id = pesquisa(pesquisa_in)
     lista_alteração[id]['nome']= nome
    

def altera_categoria_produto(pesquisa_in: str,categoria: str, lista_alteração: list):
     id = pesquisa(pesquisa_in)
     lista_alteração[id]['categoria']= categoria


def altera_preço_produto(pesquisa_in: str,preço: float, lista_alteração: list):
     id = pesquisa(pesquisa_in)
     lista_alteração[id]['preço']= preço


def altera_estoque_produto(pesquisa_in: str,estoque: int, lista_alteração: list):
     id = pesquisa(pesquisa_in)
     lista_alteração[id]['estoque']= estoque



# def view_estoque() -> bool:
#     for produto in produtos:
#         print(f'NOME:{produto['nome']}{produto['categoria']} PREÇO:{produto['preço']},Estoque:{produto['estoque']}')
#     return True
               
# def deletar_no_estoque(id: int) -> bool:
#     produtos.remove({})
#     print (produtos)
#     return True


produtos = [
    {'nome': 'Playstation 5 (Mídia Física)', 'estoque': 5, 'preço': 4699.90, 'categoria': 'Consoles'},
    {'nome': 'Nintendo Switch 2', 'estoque': 3, 'preço': 3999.90, 'categoria': 'Consoles'},
    {'nome': 'Xbox Series X', 'estoque': 6, 'preço': 5999.90, 'categoria': 'Consoles'},
    {'nome': 'Controle PS5 DualSense Edge', 'estoque': 15, 'preço': 1399.00, 'categoria': 'Acessórios'},
    {'nome': 'Controle Xbox Elite Series 2', 'estoque': 12, 'preço': 1599.00, 'categoria': 'Acessórios'},
    {'nome': 'Headset Gamer HyperX Cloud Alpha', 'estoque': 20, 'preço': 699.50, 'categoria': 'Acessórios'},
    {'nome': 'Mouse Gamer Logitech G Pro X Superlight', 'estoque': 8, 'preço': 799.00, 'categoria': 'Acessórios'},
    {'nome': 'Teclado Mecânico Redragon Kumara', 'estoque': 25, 'preço': 349.90, 'categoria': 'Acessórios'},
    {'nome': 'Monitor Gamer Samsung Odyssey G7 27"', 'estoque': 4, 'preço': 3599.99, 'categoria': 'Acessórios'},
    {'nome': 'Placa de Vídeo NVIDIA GeForce RTX 4070', 'estoque': 7, 'preço': 6899.00, 'categoria': 'Acessórios'},
    {'nome': 'Console Portátil Steam Deck (512GB)', 'estoque': 9, 'preço': 4199.00, 'categoria': 'Consoles'},
    {'nome': 'Jogo Hogwarts Legacy (PS5)', 'estoque': 30, 'preço': 299.90, 'categoria': 'Jogos'},
    {'nome': 'Assinatura Xbox Game Pass Ultimate (12 meses)', 'estoque': 50, 'preço': 539.88, 'categoria': 'Jogos'}
]

#deletar_no_estoque(0)
# pesquisa(input(),produtos)
pes

# view_estoque()