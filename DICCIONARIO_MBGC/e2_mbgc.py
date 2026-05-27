# MÓNICA GARCÍA
# DICCIONARIO EN PYTHON

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

nombre = input('¿Cómo te llamas? ❓')
edad = input('¿Cuántos años tienes? ❓')
direccion = input('¿Cuál es tu dirección? ❓')
telefono = input('¿Cuál es tu número de telefono? ❓')
clave = input('¿Cúal es tu clave? ❓')
persona = {'nombre': nombre, 'edad': edad, 'direccion': direccion, 'telefono': telefono, 'clave': clave}
print(persona['nombre'], 'tiene', persona['edad'], 'años, vive en', persona['direccion'], 'y su numero de telefono es', persona['telefono'], persona['clave'])