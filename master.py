peliculas = []
generos = []
entradas_disponibles = []

def registrar_pelicula():
    nombre = input("Ingrese el nombre de la película: ")
    genero = input("Ingrese el género: ")
    cantidad = int(input("Ingrese la cantidad de entradas disponibles: "))

    peliculas.append(nombre)
    generos.append(genero)
    entradas_disponibles.append(cantidad)

    print("Película registrada correctamente.")

def mostrar_peliculas():
    if len(peliculas) == 0:
        print("No hay películas registradas.")
    else:
        print("\n--- CARTELERA ---")
        for i in range(len(peliculas)):
            print(f"{i+1}. {peliculas[i]} - {generos[i]} (Entradas disponibles: {entradas_disponibles[i]})")

def vender_entrada():
    mostrar_peliculas()

    if len(peliculas) == 0:
        return

    opcion = int(input("Seleccione el número de la película: ")) - 1

    if 0 <= opcion < len(peliculas):
        if entradas_disponibles[opcion] > 0:
            entradas_disponibles[opcion] -= 1
            print("Entrada vendida correctamente.")
        else:
            print("No quedan entradas disponibles.")
    else:
        print("Opción inválida.")

def reponer_entradas():
    mostrar_peliculas()

    if len(peliculas) == 0:
        return

    opcion = int(input("Seleccione el número de la película: ")) - 1

    if 0 <= opcion < len(peliculas):
        cantidad = int(input("Cantidad de entradas a agregar: "))
        entradas_disponibles[opcion] += cantidad
        print("Entradas actualizadas correctamente.")
    else:
        print("Opción inválida.")

def menu():
    while True:
        print("\n===== SISTEMA DE GESTIÓN DE CINE =====")
        print("1. Registrar película")
        print("2. Mostrar películas")
        print("3. Vender entrada")
        print("4. Reponer entradas")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_pelicula()
        elif opcion == "2":
            mostrar_peliculas()
        elif opcion == "3":
            vender_entrada()
        elif opcion == "4":
            reponer_entradas()
        elif opcion == "5":
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida.")

menu()