# MÓNICA GARCÍA
# DICCIONARIO EN PYTHON

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

meses = {1: 'enero', 2: 'febrero', 3: 'marzo', 4: 'abril', 5: 'mayo', 6: 'junio',
         7: 'julio', 8: 'agosto',9: 'septiembre', 10: 'octubre', 11: 'noviembre', 12: 'diciembre', }
fecha = input(' 📆 Ingroduce una fecha en formato dd/mm/aaaa: ')
fecha = fecha.split('/')
print(fecha[0], 'de', meses[int(fecha[1])], 'de', fecha[2])