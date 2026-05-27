# MÓNICA GARCÍA
# DICCIONARIO EN PYTHON
# SOLUCION 1

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

monedas = {'Euro': '€', 'Dollar': '$', 'Yen': '¥', 'Quetzal': 'Q'}
moneda = input("Introduce una divisa: 🫥 ")
print(monedas.get(moneda.title(), " La divisa no está. 🙊"))