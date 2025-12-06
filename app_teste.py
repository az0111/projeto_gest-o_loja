import func_teste

func_teste.lista_prods()
input()
if func_teste.add_prod("Guarda-sol", 7) == True:
    print('Produto adicionado com Sucesso')
    func_teste.lista_prods()
else:
    print('Deu ruim')
input()