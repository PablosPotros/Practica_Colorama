from colorama import Fore, Back, Style

def menu():
    print(Fore.GREEN + "- Seleccione una opción -\n")
    print(Fore.WHITE + "1- Agregar musica")
    print("2- Ver playlist")
    print("3- Buscar en la playlist")
    print("4- Eliminar de la playlist")
    print("5- Salir")
    print(Style.RESET_ALL)

def agregar_musica():
    with open("playlist.txt", "w") as archivo:
        cantidadcanciones = int(input(Fore.YELLOW + "\n¿Cuantas canciones?: "))
        for i in range(cantidadcanciones):
            nombre = input(Fore.YELLOW + "\nNombre de la canción: ")
            artista = input(Fore.YELLOW + "Compositor: ")
            archivo.write(f"{nombre},{artista}\n")
            print(Fore.GREEN + "Agregada.\n")

def ver_playlist():
    print(Style.RESET_ALL)
    with open("playlist.txt", "r") as archivo:
        print(Fore.LIGHTMAGENTA_EX + "Canciones registradas:\n")
        print(archivo.read())
        archivo.close()

def buscar_en_playlist():
    print(Style.RESET_ALL)
    busqueda = input(Back.WHITE + "Musica buscada: ")
    print(Style.RESET_ALL)
    encontrado = False
    with open("playlist.txt", "r") as archivo:
        for linea in archivo:
            datos = linea.strip().split(",")
            nombre = datos[0]
            artista = datos[1]
            
            if busqueda.lower() == nombre.lower():
                print(Back.LIGHTYELLOW_EX + "\n-Canción encontrada-")
                print(Style.RESET_ALL, Fore.YELLOW + "Nombre:", nombre, "| Artista:", artista)
                print("")
                encontrado = True
                
    if encontrado == False:
            print(Style.RESET_ALL)
            print(Fore.RED + "No se encontro.\n")

def eliminar_en_playlist(): # <- Se utilizo IA (Claude) para esta función
    print(Style.RESET_ALL)
    elimbusqueda = input(Fore.LIGHTRED_EX + "Musica que quiere eliminar: ")
    elimencontrado = False
    lineas_restantes = []

    with open("playlist.txt", "r", encoding="utf-8") as archivo:
            for linea in archivo:
                if not linea.strip():
                    continue

                datos = linea.strip().split(",")
                if len(datos) < 2:
                    lineas_restantes.append(linea)
                    continue

                nombre = datos[0].strip()
                artista = datos[1].strip()

                if elimbusqueda.lower() == nombre.lower() and not elimencontrado:
                    print(Fore.LIGHTRED_EX + "\n-Se quitó de la playlist-")
                    print(Fore.LIGHTRED_EX + "Nombre:", nombre, Fore.LIGHTRED_EX + "| Artista:", artista)
                    print("")
                    elimencontrado = True
                else:
                    lineas_restantes.append(linea)
                
    if elimencontrado:
        with open("playlist.txt", "w", encoding="utf-8") as archivo:
            archivo.writelines(lineas_restantes)
    else:
        print(Style.RESET_ALL)
        print(Fore.RED + "No se encontró.\n")