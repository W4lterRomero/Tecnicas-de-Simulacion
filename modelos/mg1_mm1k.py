# Modelos M/G/1 (Servicio general) y M/M/1/K (Capacidad finita)

def resolver_mg1(lam, e_s, var_s, mostrar_pasos=True):
    # Fórmula PK (Pollaczek-Khinchine)
    if lam <= 0 or e_s <= 0 or var_s < 0:
        print("[Error] Parámetros no válidos")
        return None

    rho = lam * e_s

    if mostrar_pasos:
        print("\n" + "="*35)
        print("  DETALLE M/G/1")
        print("="*35)
        print(f"  Lambda:  {lam}")
        print(f"  Media S: {e_s}")
        print(f"  Var S:   {var_s}")
        print(f"  Rho (utilización): {rho:.4f}")

    if rho >= 1:
        if mostrar_pasos:
            print("\n  [!] Sistema Inestable (rho >= 1)")
            print("="*35)
        return {"estable": False, "rho": rho}

    # Cálculos
    lq = (rho**2 + lam**2 * var_s) / (2 * (1 - rho))
    wq = lq / lam
    w  = wq + e_s
    l  = lam * w

    if mostrar_pasos:
        print(f"\n  Lq (clientes cola): {lq:.4f}")
        print(f"  Wq (tiempo cola):   {wq*60:.2f} min")
        print(f"  W  (tiempo sist):   {w*60:.2f} min")
        print(f"  L  (clientes sist): {l:.4f}")
        print("="*35)

    return {"estable": True, "rho": rho, "lq": lq, "wq": wq, "w": w, "l": l}

def resolver_mm1k(lam, mu, k, mostrar_pasos=True):
    # Sistema con capacidad máxima K
    if lam <= 0 or mu <= 0 or k < 1:
        print("[Error] Parámetros no válidos")
        return None

    rho = lam / mu

    if mostrar_pasos:
        print("\n" + "="*35)
        print(f"  DETALLE M/M/1/{k}")
        print("="*35)
        print(f"  Lambda:  {lam}")
        print(f"  Mu:      {mu}")
        print(f"  Capacidad (K): {k}")

    # Calculamos P0
    if abs(rho - 1.0) < 1e-9:
        p0 = 1 / (k + 1)
        l  = k / 2
    else:
        p0 = (1 - rho) / (1 - rho**(k+1))
        num = rho * (1 - (k + 1) * rho**k + k * rho**(k+1))
        l  = num / ((1 - rho) * (1 - rho**(k+1)))

    pk  = p0 * (rho**k)  # Probabilidad de bloqueo (sistema lleno)
    lef = lam * (1 - pk) # Lambda efectivo
    lq  = l - (lef / mu)
    w   = l / lef if lef > 0 else 0
    wq  = lq / lef if lef > 0 else 0

    if mostrar_pasos:
        print(f"\n  P0 (prob. vacío): {p0:.4f}")
        print(f"  Pk (P bloqueo):   {pk:.4f}")
        print(f"  Lambda ef:        {lef:.4f}")
        print(f"  L  (en sist):     {l:.4f}")
        print(f"  Lq (en cola):     {lq:.4f}")
        print(f"  W  (en sist):     {w*60:.2f} min")
        print(f"  Wq (en cola):     {wq*60:.2f} min")
        print("="*35)

    return {"p0": p0, "pk": pk, "lef": lef, "l": l, "lq": lq, "w": w, "wq": wq}
