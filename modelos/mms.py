# Modelo M/M/s - s servidores, capacidad infinita
import math

def erlang_c(s, lam, mu):
    # Probabilidad de espera (Pw)
    a = lam / mu  # Carga total
    rho = a / s   # Utilización por servidor

    if rho >= 1:
        return 1.0

    # Numerador (a^s / s! * (1-rho))
    num = (a**s) / (math.factorial(s) * (1-rho))

    # Denominador (Suma de (a^k / k!) para k de 0 a s-1) + numerador
    den = sum((a**k) / math.factorial(k) for k in range(s)) + num

    return num / den

def resolver_mms(lam, mu, s, mostrar_pasos=True):
    if lam <= 0 or mu <= 0 or s < 1:
        print("[Error] Parámetros inválidos")
        return None

    rho = lam / (s * mu)

    if mostrar_pasos:
        print("\n" + "="*35)
        print(f"  DETALLE M/M/{s}")
        print("="*35)
        print(f"  Lambda: {lam}")
        print(f"  Mu:     {mu} (por serv)")
        print(f"  Utilización (rho): {rho:.4f}")

    if rho >= 1:
        if mostrar_pasos:
            print(f"\n  [!] SISTEMA INESTABLE")
            print(f"  Se necesitan al menos {math.ceil(lam/mu)} servidores.")
            print("="*35)
        return {"estable": False, "rho": rho}

    # Cálculos
    pw = erlang_c(s, lam, mu)
    Lq = pw * rho / (1 - rho)
    Wq = Lq / lam
    W  = Wq + 1/mu
    L  = lam * W
    
    # Probabilidad de sistema vacío (p0)
    a = lam/mu
    den0 = sum((a**k)/math.factorial(k) for k in range(s)) + (a**s)/(math.factorial(s)*(1-rho))
    p0 = 1/den0

    if mostrar_pasos:
        print(f"\n  P0 (prob. vacío): {p0:.4f}")
        print(f"  Pw (prob. espera): {pw:.4f}")
        print(f"  L  (clientes sist): {L:.4f}")
        print(f"  Lq (clientes cola): {Lq:.4f}")
        print(f"  W  (tiempo sist):  {W*60:.2f} min")
        print(f"  Wq (tiempo cola):  {Wq*60:.2f} min")
        print("="*35)

    return {
        "estable": True,
        "rho": rho,
        "p0": p0,
        "pw": pw,
        "L": L,
        "Lq": Lq,
        "W": W,
        "Wq": Wq
    }
