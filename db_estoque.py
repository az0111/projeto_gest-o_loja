from json import dumps, loads
from os import path

lista_estoque = 'p1/database/db_estoque.txt'
estoque_temporario = 'p1/database/db_temp_estoque.txt'

def inicializa_estoque():
    '''
    
    Lê o arquivo de estoque e retorna uma lista de produtos em formato de dicionário.
    
    Caso o arquivo não exista ou ocorra erro, retorna uma lista vazia.
    
    '''
    try:
        produtos = []
        with open(lista_estoque, 'r', encoding='utf-8') as estoque_arquivo:
            for line in estoque_arquivo:
                line = line.strip()
                if line:
                    produtos.append(loads(line))
        return produtos
    except:
        return []

def salva_estoque(produtos: list):
    '''
    Salva a lista de produtos no arquivo de estoque, sobrescrevendo o conteúdo.
  
    Retorna True em caso de sucesso ou False se ocorrer erro.

    '''
    try:
        with open(lista_estoque, 'w', encoding='utf-8') as estoque_arquivo:
            for produto in produtos:
                estoque_arquivo.write(dumps(produto, ensure_ascii=False) + '\n')
        return True
    except:
        return False

def carregar_temp_estoque():
    '''

    Carrega o estoque temporário se existir; caso contrário,
    cria uma cópia do estoque oficial e salva no arquivo temporário.
    
    Retorna a lista de produtos ou False em caso de erro.
    
    '''
    try:
        if path.exists(estoque_temporario):
            with open(estoque_temporario, 'r', encoding='utf-8') as temp:
                conteudo = temp.read().strip()
                if conteudo:
                    return loads(conteudo)
        
        estoque = inicializa_estoque()
    
        with open(estoque_temporario, 'w', encoding='utf-8') as temp:
            temp.write(dumps(estoque, ensure_ascii=False))
    
        return True
    except:
        return False

def salva_temp_estoque(lista: list):
    '''
    Sobrescreve o arquivo temporário com a lista de produtos fornecida.

    Retorna True em caso de sucesso ou False em caso de erro.

    '''
    try:
        with open(estoque_temporario, 'w', encoding='utf-8') as f:
            f.write(dumps(lista, ensure_ascii=False) + '\n')
        return True
    except:
        return False

def altera_estoque(lista_temporaria: list):
    
    '''
    Sobrescreve o estoque oficial com a lista temporária e limpa o temporário
    
    Atualiza o estoque oficial usando a lista temporária e limpa o arquivo temporário.
    
    Retorna True em caso de sucesso ou False se ocorrer erro.

    '''
    try:
        with open(lista_estoque, 'w', encoding='utf-8') as f:
            for produto in lista_temporaria:
                f.write(dumps(produto, ensure_ascii=False) + '\n')

        with open(estoque_temporario, 'w', encoding='utf-8') as temp:
            temp.write('')
        return True
    except:
        return False    
    
    