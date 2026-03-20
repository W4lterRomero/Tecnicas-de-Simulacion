"""
======================================================
         CALCULADORA DE TEORÍA DE COLAS
   Modelos: M/M/1 · M/M/s · M/G/1 · M/M/1/K
======================================================

Uso: python main.py
"""

import sys
import os

# Ruta para importar los modelos
sys.path.insert(0, os.path.dirname(__file__))

# Importamos las funciones de los otros archivos
from modelos.mm1    import resolver_mm1, analizar_sensibilidad_mm1
from modelos.mms    import resolver_mms
from modelos.mg1_mm1k import resolver_mg1, resolver_mm1k


# --- Funciones de utilidad ---

def leer_float(txt, solo_pos=True):
    """Pide un decimal con validación."""
    while True:
        try:
            n = float(input(f"  {txt}: "))
            if solo_pos and n <= 0:
                print("  [!] Debe ser mayor a 0.")
                continue
            return n
        except ValueError:
            print("  [!] Valor no válido (ej: 5.5).")


def leer_int(txt, min_val=1):
    """Pide un entero con validación."""
    while True:
        try:
            n = int(input(f"  {txt}: "))
            if n < min_val:
                print(f"  [!] El mínimo es {min_val}.")
                continue
            return n
        except ValueError:
            print("  [!] Solo números enteros.")


def elegir(opciones):
    """Valida la opción elegida."""
    while True:
        op = input("  > ").strip().lower()
        if op in opciones:
            return op
        print(f"  [!] Inválido. Opciones: {', '.join(opciones)}")


# --- Secciones por modelo ---

def menu_mm1():
    print("\n" + "-" * 40)
    print("  MODELO M/M/1 (1 Servidor)")
    print("-" * 40)

    lam = leer_float("Lambda (λ)")
    mu  = leer_float("Mu (μ)")

    resolver_mm1(lam, mu, mostrar_pasos=True)

    print("\n  ¿Ver sensibilidad de Wq variando λ? [s/n]")
    if elegir(["s", "n"]) == "s":
        l_ini = leer_float("λ inicial")
        l_fin = leer_float("λ final (debe ser < μ)")
        cant = leer_int("Puntos a mostrar", min_val=2)
        
        paso = (l_fin - l_ini) / (cant - 1)
        valores = [round(l_ini + i * paso, 4) for i in range(cant)]
        analizar_sensibilidad_mm1(valores, mu)


def menu_mms():
    print("\n" + "-" * 40)
    print("  MODELO M/M/s (Multiservidor)")
    print("-" * 40)

    lam = leer_float("Lambda (λ)")
    mu  = leer_float("Mu (μ)")
    s   = leer_int("Servidores (s)")

    res = resolver_mms(lam, mu, s, mostrar_pasos=True)

    if res.get("estable") and s > 1:
        print(f"\n  ¿Comparar con s-1 o s+1? [menos/mas/no]")
        op = elegir(["menos", "mas", "no"])
        if op == "menos":
            print(f"\n--- Con s = {s-1} ---")
            resolver_mms(lam, mu, s - 1, mostrar_pasos=True)
        elif op == "mas":
            print(f"\n--- Con s = {s+1} ---")
            resolver_mms(lam, mu, s + 1, mostrar_pasos=True)


def menu_mg1():
    print("\n" + "-" * 40)
    print("  MODELO M/G/1 (Servicio General)")
    print("-" * 40)
    print("  (Usa horas para tiempo y varianza)")

    lam   = leer_float("Lambda (λ)")
    E_S   = leer_float("Media servicio E[S]")
    Var_S = leer_float("Varianza servicio Var[S]", solo_pos=False)

    resolver_mg1(lam, E_S, Var_S, mostrar_pasos=True)


def menu_mm1k():
    print("\n" + "-" * 40)
    print("  MODELO M/M/1/K (Capacidad Finita)")
    print("-" * 40)

    lam = leer_float("Lambda (λ)")
    mu  = leer_float("Mu (μ)")
    K   = leer_int("Capacidad (K)")

    resolver_mm1k(lam, mu, K, mostrar_pasos=True)

    print("\n  ¿Comparar con M/M/1 infinito? [s/n]")
    if elegir(["s", "n"]) == "s":
        print("\n--- Sistema M/M/1 normal ---")
        resolver_mm1(lam, mu, mostrar_pasos=True)


# --- Menu e inicio ---

MENU = """
--------------------------------------
    TEORÍA DE COLAS - PRINCIPAL
--------------------------------------
 [1] M/M/1   (1 serv, inf)
 [2] M/M/s   (s serv, inf)
 [3] M/G/1   (1 serv, gen)
 [4] M/M/1/K (1 serv, fin)
 [0] Salir
--------------------------------------"""

OPCIONES = {
    "1": menu_mm1,
    "2": menu_mms,
    "3": menu_mg1,
    "4": menu_mm1k,
}

def main():
    while True:
        print(MENU)
        op = elegir(["0", "1", "2", "3", "4"])

        if op == "0":
            print("\nAdiós.\n")
            break

        if op in OPCIONES:
            OPCIONES[op]()
        
        input("\n[ Enter para continuar ]")

if __name__ == "__main__":
    main()
