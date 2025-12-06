from json import loads, dumps
from os import path

lista_clientes = 'p1/database/db_clientes.txt'
clientes_temporario = 'p1/database/db_temp_clientes.txt'

class Cachorro(self):
    def __init__(self, raca: str, idade: int):
        self.raca = raca
        self.idade = idade
    def latir(self):
        return 'auau'



dog = Cachorro('Shitzu',3)
dog.idade
dog.raca

dog.latir(dog2)


def inicializa_clientes():

    '''

        
    Retorna a lista de clientes e um indicador booleano informando se a leitura ocorreu com sucesso. 
    Em caso de erro, retorna uma lista vazia e False.

    '''

    try:
        clientes = []
        with open(lista_clientes, 'r', encoding='utf-8') as clientes_arquivo:
            for line in clientes_arquivo:
                line = line.strip()
                if line:
                    clientes.append(loads(line))
        return clientes, True
    except: 
        return [], False

def salva_clientes(clientes: list):

    '''
    Sobrescreve o arquivo de clientes com todos os registros fornecidos.

    Cada cliente é convertido para JSON e gravado em uma nova linha.
    
    Retorna True em caso de sucesso ou False se ocorrer qualquer erro durante a escrita.

    '''

    try:
        with open(lista_clientes, 'w', encoding='utf-8') as clientes_arquivo:
            for cliente in clientes:
                clientes_arquivo.write(dumps(cliente, ensure_ascii=False) + '\n')
        return True
    except:
        return False

def carregar_temp_clientes():

    '''
    Carrega os dados do arquivo temporário de clientes, caso ele exista e contenha conteúdo.
    Se o temporário estiver vazio ou não existir, recria o arquivo gerando uma cópia
    baseada nos dados do arquivo oficial de clientes.

    Retorna a lista de clientes carregada ou True quando o temporário é recriado.
    Retorna False em caso de erro durante leitura ou escrita.
    '''

    try:
        if path.exists(clientes_temporario):
            with open(clientes_temporario, 'r', encoding='utf-8') as temp:
                conteudo = temp.read().strip()
                if conteudo:
                    return loads(conteudo)

        clientes = inicializa_clientes()

        with open(clientes_temporario, 'w', encoding='utf-8') as temp:
            temp.write(dumps(clientes, ensure_ascii=False))

        return True
    except:
        return False

def salva_temp_clientes(lista: list):



    try:
        with open(clientes_temporario, 'w', encoding='utf-8') as temp:
            temp.write(dumps(lista, ensure_ascii=False) + '\n')
        return True
    except:
        return False
def altera_clientes(lista_temporaria: list):



    try:
        with open(lista_clientes, 'w', encoding='utf-8') as f:
            for cliente in lista_temporaria:
                f.write(dumps(cliente, ensure_ascii=False) + '\n')
        
        with open(clientes_temporario, 'w', encoding='utf-8') as temp:
            temp.write('')
        return True
    except:
        return False