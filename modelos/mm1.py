# Modelo M/M/1 - Un solo servidor, capacidad infinita

def resolver_mm1(lam, mu, mostrar_pasos=True):
    # Validamos que los datos tengan sentido
    if lam <= 0 or mu <= 0:
        print("[Error] Lambda y Mu deben ser mayores a 0")
        return None

    rho = lam / mu

    if mostrar_pasos:
        print("\n" + "="*30)
        print("  DETALLE M/M/1")
        print("="*30)
        print(f"  Lambda: {lam}")
        print(f"  Mu:     {mu}")
        print(f"  Utilización (rho): {rho:.4f}")

        if rho >= 1:
            print(f"\n  [!] SISTEMA INESTABLE")
            print(f"  Lambda ({lam}) >= Mu ({mu}). La cola no para de crecer.")
            print("="*30)

    if rho >= 1:
        return {"estable": False, "rho": rho}

    # Fórmulas
    p0 = 1 - rho
    L  = rho / (1 - rho)
    Lq = (rho**2) / (1 - rho)
    W  = 1 / (mu - lam)
    Wq = lam / (mu * (mu - lam))

    if mostrar_pasos:
        print(f"\n  P0 (prob. vacío): {p0:.4f}")
        print(f"  L  (clientes en sist): {L:.4f}")
        print(f"  Lq (clientes en cola): {Lq:.4f}")
        print(f"  W  (tiempo en sist):  {W*60:.2f} min")
        print(f"  Wq (tiempo en cola):  {Wq*60:.2f} min")
        print("="*30)

    return {
        "estable": True,
        "rho": rho,
        "p0": p0,
        "L": L,
        "Lq": Lq,
        "W": W,
        "Wq": Wq
    }

def analizar_sensibilidad_mm1(lam_vals, mu):
    print("\n--- Sensibilidad de Wq vs Lambda ---")
    print(f"{'Lambda':<10} | {'Wq (min)':<10}")
    print("-" * 25)
    for l in lam_vals:
        if l < mu:
            wq = (l / (mu * (mu - l))) * 60
            print(f"{l:<10} | {wq:<10.2f}")
        else:
            print(f"{l:<10} | Inestable")
