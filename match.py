import numpy as np

def l_networks(ZL, Z0=50):
    """Return L-network solutions as lists of (type, value), starting at the load."""
    sols = []
    R, X = ZL.real, ZL.imag
    YL = 1 / ZL
    G, B = YL.real, YL.imag

    if R <= Z0:                      # series element first, then shunt
        for Xt in {np.sqrt(R*(Z0-R)), -np.sqrt(R*(Z0-R))}:
            sols.append([("series", Xt - X), ("shunt", Xt/(R*Z0))])

    if G <= 1/Z0:                    # shunt element first, then series
        for Bt in {np.sqrt(G/Z0 - G**2), -np.sqrt(G/Z0 - G**2)}:
            sols.append([("shunt", Bt - B), ("series", Bt*Z0/G)])
    return sols

def component(kind, value, f):
    w = 2*np.pi*f
    if abs(value) < 1e-12:
        return f"no {kind} element"
    if kind == "series":             # value is reactance in ohms
        part = f"L = {value/w*1e9:.2f} nH" if value > 0 else f"C = {-1/(w*value)*1e12:.2f} pF"
    else:                            # value is susceptance in siemens
        part = f"C = {value/w*1e12:.2f} pF" if value > 0 else f"L = {-1/(w*value)*1e9:.2f} nH"
    return f"{kind} {part}"

def input_impedance(ZL, sol):
    Z = ZL
    for kind, v in sol:
        Z = Z + 1j*v if kind == "series" else 1/(1/Z + 1j*v)
    return Z

if __name__ == "__main__":
    ZL, f = 100 + 50j, 1e9
    for n, sol in enumerate(l_networks(ZL), 1):
        parts = ", then ".join(component(k, v, f) for k, v in sol)
        print(f"Solution {n}: {parts}  ->  Zin = {input_impedance(ZL, sol):.2f}")