# MÓNICA GARCÍA
# DICCIONARIO EN PYTHON

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")
curso = {' 🟰 Matemáticas': 6, ' 🏋️ Fisica': 4, ' 🧪 Quimica': 5, ' 🖥️ Analisis de Sistemas': 10, ' 📲 Tecnologia': 10}
total_creditos = 0
for asignatura, creditos in curso.items():
    print(asignatura, 'tiene', creditos, 'creditos')
    total_creditos += creditos
print(' 📚 Numero total de creditos del curso: ', total_creditos)