

Albumes = {
    "AL001": ["Tierra y Mar", "Los Porteños", "Rock", 2018, "Sonido Sur"],
    "AL002": ["Noche Eterna", "Dark Room", "Metal", 2020, "NightLabel"],
    "AL003": ["Pop Hits 2022", "Varios", "Pop", 2022, "GlobalBeast"],
    "AL004": ["Alma Latina", "C. Reyes", "Salsa", 2019, "RitmoVivo"],
    "AL005": ["Jazz en Casa", "The Blue Trio", "Jazz", 2021, "BlueNote"],
    "AL006": ["Electronica 5.0", "DJ Phantom", "Electronica", 2023, "WaveSound"]
}

Catalogo = {
    "AL001": [9990, 8],
    "AL002": [11990, 0],
    "AL003": [7990, 15],
    "AL004": [9990, 4],
    "AL005": [13990, 2],
    "AL006": [8990, 7]
}

generos = ["rock", "pop", "jazz", "metal", "salsa", "electronica"]


def menu():
    print("\n==============================")
    print("1. Copias por género")
    print("2. Álbumes por rango de precio")
    print("3. Actualizar precio")
    print("4. Agregar álbum")
    print("5. Eliminar álbum")
    print("6. Salir")
    print("==============================")


def copias_genero():
    genero = input("Ingrese el género: ").strip().lower()

    if genero not in generos:
        print("El género no es válido.")
        return

    encontrados = False

    for codigo, datos in Albumes.items():
        if datos[2].lower() == genero:
            precio, stock = Catalogo[codigo]
            print(f"{codigo}: {datos[0]} | Stock: {stock}")
            encontrados = True

    if not encontrados:
        print("No existen álbumes de ese género.")


def rango_precio():
    try:
        minimo = int(input("Precio mínimo: "))
        maximo = int(input("Precio máximo: "))

        if minimo > maximo:
            print("El precio mínimo no puede ser mayor que el máximo.")
            return

        encontrados = False

        for codigo, datos in Catalogo.items():
            precio, stock = datos

            if minimo <= precio <= maximo:
                print(f"{codigo}: {Albumes[codigo][0]} | ${precio} | Stock: {stock}")
                encontrados = True

        if not encontrados:
            print("No hay álbumes en ese rango.")

    except ValueError:
        print("Debe ingresar números enteros.")


def actualizar_precio():
    codigo = input("Ingrese el código del álbum: ").upper()

    if codigo not in Albumes:
        print("El código no existe.")
        return

    try:
        nuevo_precio = int(input("Ingrese el nuevo precio: "))
        Catalogo[codigo][0] = nuevo_precio
        print("Precio actualizado correctamente.")
    except ValueError:
        print("El precio debe ser un número entero.")


def agregar_album():
    codigo = input("Código del álbum: ").upper()

    if codigo in Albumes:
        print("Ese código ya existe.")
        return

    titulo = input("Título: ")
    artista = input("Artista: ")
    genero = input("Género: ").capitalize()

    try:
        anio = int(input("Año: "))
        precio = int(input("Precio: "))
        stock = int(input("Stock: "))
        sello = input("Sello discográfico: ")

        Albumes[codigo] = [titulo, artista, genero, anio, sello]
        Catalogo[codigo] = [precio, stock]

        print("Álbum agregado correctamente.")

    except ValueError:
        print("Año, precio y stock deben ser números enteros.")


def eliminar_album():
    codigo = input("Ingrese el código del álbum: ").upper()

    if codigo in Albumes:
        del Albumes[codigo]
        del Catalogo[codigo]
        print("Álbum eliminado correctamente.")
    else:
        print("El código no existe.")


opcion = 0

while opcion != 6:
    menu()

    try:
        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:
            copias_genero()
        elif opcion == 2:
            rango_precio()
        elif opcion == 3:
            actualizar_precio()
        elif opcion == 4:
            agregar_album()
        elif opcion == 5:
            eliminar_album()
        elif opcion == 6:
            print("Programa finalizado.")
        else:
            print("Opción no válida.")

    except ValueError:
        print("Debe ingresar un número entero.")
