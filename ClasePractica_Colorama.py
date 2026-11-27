import ClasePractica_ColoramaFUNCIONES
from colorama import Fore, Back, Style

print(Fore.GREEN + "\n-- Bienvenido al Gestor de Playlist --\n")

while True:
    ClasePractica_ColoramaFUNCIONES.menu()
    print(Style.RESET_ALL)
    
    opcion = int(input(Back.WHITE + "Opción: "))
    print(Style.RESET_ALL)
    if opcion == 1:
        ClasePractica_ColoramaFUNCIONES.agregar_musica()
    
    elif opcion == 2:
        ClasePractica_ColoramaFUNCIONES.ver_playlist()

    elif opcion == 3:
        ClasePractica_ColoramaFUNCIONES.buscar_en_playlist()

    elif opcion == 4:
        ClasePractica_ColoramaFUNCIONES.eliminar_en_playlist()

    elif opcion == 5:
        print(Fore.YELLOW + "Cerrando gestor.")
        break