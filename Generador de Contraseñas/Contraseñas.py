import random
import string

def mostrar_bienvenida():
    print("\n╔" + "═" * 40 + "╗")
    print("║" + "---WELCOME---".center(40) + "║")
    print("║" + "Generador de Contraseñas V0.1".center(40) + "║")
    print("║" + "•»-----------( •○• )-----------«•".center(40) + "║")
    print("╚" + "═" * 40 + "╝\n")

def mostrar_menu():
    print("Seleccione una de las siguientes opciones:\n")
    print("  » 1. Generar contraseña solo de Letras.")
    print("  » 2. Generar contraseña solo de Números.")
    print("  » 3. Generar contraseña de Letras y Números.")
    print("  » 4. Generar contraseña de Letras, Números y Caracteres.")
    print("  » 0. Salir.\n")

def pedir_longitud():
    while True:
        try:
            longitud = int(input("  ► ¿Qué longitud desea para la contraseña? "))
            if longitud <= 0:
                print("  [!] La longitud debe ser mayor a 0.\n")
            else:
                return longitud
        except ValueError:
            print("  [!] Ingrese un número válido.\n")

def generar_contrasena(opcion, longitud):
    if opcion == 1:
        caracteres = string.ascii_letters
    elif opcion == 2:
        caracteres = string.digits
    elif opcion == 3:
        caracteres = string.ascii_letters + string.digits
    elif opcion == 4:
        caracteres = string.ascii_letters + string.digits + string.punctuation

    return "".join(random.choice(caracteres) for _ in range(longitud))

def mostrar_contrasena(contrasena):
    print("\n" + "─" * 42)
    print("  ✔ Contraseña generada:")
    print(f"\n      ➤  {contrasena}\n")
    print("─" * 42)

def preguntar_repetir():
    while True:
        respuesta = input("\n  ¿Desea generar otra contraseña? (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        print("  [!] Por favor ingrese 's' para sí o 'n' para no.")

def salir():
    while True:
        confirmacion = input("\n  ¿Está seguro que desea salir? (s/n): ").strip().lower()
        if confirmacion == "s":
            print("\n  ¡Hasta luego! 👋\n")
            return True
        elif confirmacion == "n":
            return False
        print("  [!] Por favor ingrese 's' para sí o 'n' para no.")

def main():
    mostrar_bienvenida()

    while True:
        mostrar_menu()
        opcion_str = input("  ► Escriba la opcion seleccionada: ").strip()

        if not opcion_str.isdigit():
            print("  [!] Opción inválida. Ingrese un número del menú.\n")
            continue

        opcion = int(opcion_str)

        if opcion == 0:
            if salir():
                break
            else:
                print()
                continue

        if opcion not in (1, 2, 3, 4):
            print("  [!] Opción no válida. Elija entre 0 y 4.\n")
            continue

        while True:
            longitud = pedir_longitud()
            contrasena = generar_contrasena(opcion, longitud)
            mostrar_contrasena(contrasena)

            if not preguntar_repetir():
                print()
                break

main()