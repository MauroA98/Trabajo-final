import random

tickets = {}  # Diccionario: clave = número de ticket, valor = datos del ticket

def alta_ticket():
    while True:
        nombre = input("Nombre: ")
        sector = input("Sector: ")
        asunto = input("Asunto: ")
        problema = input("Descripción del problema: ")

        numero = random.randint(1000, 9999)
        while numero in tickets:  # Evitar duplicados
            numero = random.randint(1000, 9999)

        tickets[numero] = {
            "nombre": nombre,
            "sector": sector,
            "asunto": asunto,
            "problema": problema
        }

        print("\n--- Ticket generado ---")
        print(f"Número: {numero}")
        print(f"Nombre: {nombre}")
        print(f"Sector: {sector}")
        print(f"Asunto: {asunto}")
        print(f"Problema: {problema}")
        print("------------------------\n")

        otro = input("¿Generar otro ticket? (s/n): ").lower()
        if otro != "s":
            break


def leer_ticket():
    while True:
        try:
            numero = int(input("Ingrese el número de ticket: "))
        except ValueError:
            print("Debe ingresar un número válido.\n")
            continue

        if numero in tickets:
            datos = tickets[numero]
            print("\n--- Datos del ticket ---")
            print(f"Número: {numero}")
            print(f"Nombre: {datos['nombre']}")
            print(f"Sector: {datos['sector']}")
            print(f"Asunto: {datos['asunto']}")
            print(f"Problema: {datos['problema']}")
            print("-------------------------\n")
        else:
            print("No existe un ticket con ese número.\n")

        otro = input("¿Consultar otro ticket? (s/n): ").lower()
        if otro != "s":
            break


def salir():
    while True:
        confirmacion = input("¿Está seguro que desea salir? (s/n): ").lower()
        if confirmacion == "s":
            return True
        elif confirmacion == "n":
            return False
        else:
            print("Opción inválida. Responda 's' o 'n'.")


def menu():
    while True:
        print("\n===== SISTEMA DE TICKETS =====")
        print("1. Alta ticket")
        print("2. Leer ticket")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            alta_ticket()
        elif opcion == "2":
            leer_ticket()
        elif opcion == "3":
            if salir():
                print("¡Hasta luego!")
                break
        else:
            print("Opción inválida. Intente nuevamente.\n")


if __name__ == "__main__":
    menu()

    """
    Este programa es un sistema de tickets que permite a los usuarios generar y consultar tickets de soporteimport random
import json
import os

ARCHIVO = "tickets.json"


def cargar_tickets():
    """Carga los tickets guardados desde el archivo JSON, si existe."""
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            datos = json.load(f)
            # JSON guarda las claves como strings, las convertimos a int
            return {int(k): v for k, v in datos.items()}
    return {}


def guardar_tickets():
    """Guarda el diccionario de tickets en el archivo JSON."""
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(tickets, f, indent=4, ensure_ascii=False)


tickets = cargar_tickets()  # Diccionario: clave = número de ticket, valor = datos del ticket


def alta_ticket():
    while True:
        nombre = input("Nombre: ")
        sector = input("Sector: ")
        asunto = input("Asunto: ")
        problema = input("Descripción del problema: ")

        numero = random.randint(1000, 9999)
        while numero in tickets:  # Evitar duplicados
            numero = random.randint(1000, 9999)

        tickets[numero] = {
            "nombre": nombre,
            "sector": sector,
            "asunto": asunto,
            "problema": problema
        }

        guardar_tickets()  # Persistimos el nuevo ticket en el archivo

        print("\n--- Ticket generado ---")
        print(f"Número: {numero}")
        print(f"Nombre: {nombre}")
        print(f"Sector: {sector}")
        print(f"Asunto: {asunto}")
        print(f"Problema: {problema}")
        print("------------------------\n")

        otro = input("¿Generar otro ticket? (s/n): ").lower()
        if otro != "s":
            break


def leer_ticket():
    while True:
        try:
            numero = int(input("Ingrese el número de ticket: "))
        except ValueError:
            print("Debe ingresar un número válido.\n")
            continue

        if numero in tickets:
            datos = tickets[numero]
            print("\n--- Datos del ticket ---")
            print(f"Número: {numero}")
            print(f"Nombre: {datos['nombre']}")
            print(f"Sector: {datos['sector']}")
            print(f"Asunto: {datos['asunto']}")
            print(f"Problema: {datos['problema']}")
            print("-------------------------\n")
        else:
            print("No existe un ticket con ese número.\n")

        otro = input("¿Consultar otro ticket? (s/n): ").lower()
        if otro != "s":
            break


def salir():
    while True:
        confirmacion = input("¿Está seguro que desea salir? (s/n): ").lower()
        if confirmacion == "s":
            return True
        elif confirmacion == "n":
            return False
        else:
            print("Opción inválida. Responda 's' o 'n'.")


def menu():
    while True:
        print("\n===== SISTEMA DE TICKETS =====")
        print("1. Alta ticket")
        print("2. Leer ticket")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            alta_ticket()
        elif opcion == "2":
            leer_ticket()
        elif opcion == "3":
            if salir():
                print("¡Hasta luego!")
                break
        else:
            print("Opción inválida. Intente nuevamente.\n")


if __name__ == "__main__":
    menu()"""