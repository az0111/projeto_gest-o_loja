from func_aux import cls_screen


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

# Inventário geral;
def sum_all_itens()->int:
    sum = 0
    for item in produtos:
        sum += item['estoque']
    return sum

# Preço de Inventário por produto;
def calc_price(prod_id)-> float:
    return produtos[prod_id]['preço'] * produtos[prod_id]['estoque']

# listar todos os produtos
def list_all_prod():
    id = 0
    print('Id do Produto || Nome || Preço || Qtde em Estoque')
    for produto in produtos:
        print(f'{id} - {produto['nome']} || R${produto['preço']} || {produto['estoque']}')
        id += 1
    print('Id do Produto || Nome || Preço || Qtde em Estoque')
    
# Informações de um ítem específico (pela id || pelo nome);
# Busca Produtos (retorna ID);

cls_screen()
while True:
    print(f'{'Harold Games!':^20}')
    print('Controle de estoque!')
    print('Por favor, escolha uma opção digitando o número correspondente.')
    print('''
        1. Listar todos os produtos.
        2. Consultar produto por ID.
        3. Preço de Inventário por produto;.
        4. Somatória de todos os itens no estoque (marcus).
        '''
        )
    user_choice = input('>> ')
    match user_choice:
        case '1':
            cls_screen()
            list_all_prod()

        case '2':
            ...
        case '3':
            list_all_prod()
            price = calc_price(int(input('Digite o ID do produto')))
            print(f'O preço somado é R${price:.2f}')

        case '4':
            print(f'A soma de todos os ítens é {sum_all_itens()}')

        case _:
            ...
    input('Pressione Enter para continuar')