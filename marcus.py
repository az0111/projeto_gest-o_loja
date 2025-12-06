from db_estoque import *
import atexit
lista = inicializa_estoque()
atexit.register(altera_estoque, lista)


