produtos = [
    {"nome": "protetor solar", "estoque": 15},
    {"nome": "guarda-sol", "estoque": 8},
    {"nome": "cadeira", "estoque": 12},
    {"nome": "toalha", "estoque": 18},
    {"nome": "óculos de sol", "estoque": 20},
    {"nome": "chapéu", "estoque": 14},
    {"nome": "balde de areia", "estoque": 5},
    {"nome": "boia", "estoque": 10},
    {"nome": "raquete de frescobol", "estoque": 17},
    {"nome": "saída de praia", "estoque": 3},
    {"nome": "barraca", "estoque": 9},
]

def lista_prods():
    for prod in produtos:
        print(f'Nome do Produto: {prod['nome']}, Qunatidade em Estoque: {prod['estoque']}')
def add_prod(nome_prod: str, qtd_estoque: int) -> bool:
    produtos.append({'nome':nome_prod,'estoque':qtd_estoque })
    return True

