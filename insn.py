"""insn.py
Script simples em Python com menu interativo.
"""

import random
import sys


def calcular_media(notas):
    if not notas:
        raise ValueError("Nenhuma nota fornecida")
    return sum(notas) / len(notas)


def gerar_numero_aleatorio(minimo=1, maximo=100):
    return random.randint(minimo, maximo)


def celsius_para_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def fahrenheit_para_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def ler_lista_de_notas():
    texto = input("Digite as notas separadas por espaço: ").strip()
    if not texto:
        return []
    return [float(valor) for valor in texto.split()]


def mostrar_menu():
    print("\n=== Menu Python rápido ===")
    print("1. Gerar número aleatório")
    print("2. Calcular média de notas")
    print("3. Converter temperatura")
    print("4. Sair")


def executar_conversao():
    print("\nConverter temperatura")
    print("a. Celsius para Fahrenheit")
    print("b. Fahrenheit para Celsius")
    escolha = input("Escolha uma opção (a/b): ").strip().lower()
    if escolha == "a":
        celsius = float(input("Temperatura em Celsius: "))
        print(f"{celsius:.2f} °C = {celsius_para_fahrenheit(celsius):.2f} °F")
    elif escolha == "b":
        fahrenheit = float(input("Temperatura em Fahrenheit: "))
        print(f"{fahrenheit:.2f} °F = {fahrenheit_para_celsius(fahrenheit):.2f} °C")
    else:
        print("Opção inválida.")


def main():
    while True:
        mostrar_menu()
        escolha = input("Escolha uma opção (1-4): ").strip()

        if escolha == "1":
            numero = gerar_numero_aleatorio()
            print(f"Número aleatório gerado: {numero}")
        elif escolha == "2":
            try:
                notas = ler_lista_de_notas()
                if not notas:
                    print("Nenhuma nota informada.")
                else:
                    media = calcular_media(notas)
                    print(f"Média das notas: {media:.2f}")
            except ValueError as error:
                print(f"Erro: {error}")
            except Exception:
                print("Entrada inválida. Use números separados por espaço.")
        elif escolha == "3":
            try:
                executar_conversao()
            except ValueError:
                print("Entrada inválida. Digite um número válido.")
        elif escolha == "4":
            print("Saindo...")
            sys.exit(0)
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
