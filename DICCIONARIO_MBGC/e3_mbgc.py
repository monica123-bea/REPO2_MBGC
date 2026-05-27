# MÓNICA GARCÍA
# DICCIONARIO EN PYTHON
from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

frutas = {'platano': 1.35, 'Manzana': 0.8, 'pera': 0.85, 'naranja': 0.7}
fruta = input(' 🍉 ¿Qué fruta quieres? 🍇').title()
kg = float(input('¿Cuánnntos kilos? ⚖️'))
if fruta in frutas:
    print(kg, 'Kilos de', fruta, 'vale Q.', frutas[fruta]*kg)
else:
    print("Lo siento, la fruta", fruta, "no está disponible. ")