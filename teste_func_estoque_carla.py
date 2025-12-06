from time import sleep


def add_produto(nome: str, categoria: str, preço: float, estoque: int) -> bool:
    produtos.append({'nome':nome, 'categoria': categoria, 'preço':preço,'estoque':estoque})

    return True


def pesquisa (pesquisa_inp: str) ->int:
    id = 0
    items_encontrados = []
    for prod in produtos:
        for key,value in prod.items():
            if pesquisa_inp in str(value):
                items_encontrados.append({id:prod})
        id += 1
    id2 = 0
    print('Id do produto || Nome || Preço || Quantidade no estoque')
#    for     
    print(items_encontrados)
    return int(input('Escreva o ID do produto escolhido! --> '))


def altera_produto():
    ...


def apaga_prod(pesquisa_in: str):
    pesquisa()
    
    
    return True





def list_all_prod():
    id = 0
    print('Id do produto || Nome || Preço || Quantidade no estoque')
    for id_prod in produtos:
        print(f'{id} - {id_prod['nome']} ||{id_prod['categoria']} ||  R${id_prod['preço']} || {id_prod['estoque']}  ')
        id += 1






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
# pesquisa(input())
# list_all_prod()

# view_estoque()