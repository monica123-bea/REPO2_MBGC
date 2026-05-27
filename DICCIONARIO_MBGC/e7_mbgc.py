# MÓNICA GARCÍA
# DICCIONARIO EN PYTHON

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")
carrito_compra = {}
continuar = True
while continuar:
    item = input('Introduce un articulo: ')
    precio = float(input('Introduce el precio de ' + item + ': '))
    carrito_compra[item] = precio
    continuar = input('¿Quieres añadir articulos a la lista (Si/No)? ') == "Si"
coste = 0
print('Lista de la compra')
for item, precio in carrito_compra.items():
    print(item, '\t', precio)
    coste += precio
print('Coste total: ', coste)