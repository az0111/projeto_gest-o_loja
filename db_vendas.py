from json import dumps, loads
from os import path

lista_vendas = 'p1/database/db_vendas.txt'
vendas_temporario = 'p1/database/db_temp_vendas.txt'

def inicializa_vendas():
    try:
        vendas = []
        with open(lista_vendas, 'r', encoding='utf-8') as arquivo:
            for line in arquivo:
                line = line.strip()
                if line:
                    vendas.append(loads(line))
        return vendas
    except:
        return []

def salva_vendas(vendas: list):
    try:
        with open(lista_vendas, 'w', encoding='utf-8') as arquivo:
            for venda in vendas:
                arquivo.write(dumps(venda, ensure_ascii=False) + '\n')
        return True
    except:
        return False

def carregar_temp_vendas():
    try:
        if path.exists(vendas_temporario):
            with open(vendas_temporario, 'r', encoding='utf-8') as temp:
                conteudo = temp.read().strip()
                if conteudo:
                    return loads(conteudo)

        vendas = inicializa_vendas()

        with open(vendas_temporario, 'w', encoding='utf-8') as temp:
            temp.write(dumps(vendas, ensure_ascii=False))

        return True
    except:
        return False

def salva_temp_vendas(lista: list):
    try:
        with open(vendas_temporario, 'w', encoding='utf-8') as temp:
            temp.write(dumps(lista, ensure_ascii=False) + '\n')
        return True
    except:
        return False

def altera_vendas(lista_temporaria: list):
    try:
        with open(lista_vendas, 'w', encoding='utf-8') as f:
            for venda in lista_temporaria:
                f.write(dumps(venda, ensure_ascii=False) + '\n')

        with open(vendas_temporario, 'w', encoding='utf-8') as temp:
            temp.write('')
        return True
    except:
        return False
