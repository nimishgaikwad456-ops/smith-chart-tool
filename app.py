import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
from match import l_networks, component, input_impedance

Z0 = 50

def gamma(Z):
    return (Z - Z0) / (Z + Z0)

def draw_grid(ax):
    x = np.tan(np.linspace(-np.pi/2 + 0.001, np.pi/2 - 0.001, 600))
    for r in [0, 0.2, 0.5, 1, 2, 5]:                  # constant resistance
        g = gamma(Z0*(r + 1j*x*10))
        ax.plot(g.real, g.imag, color="lightgray", lw=0.8)
    r = np.linspace(0, 100, 5000)
    for xv in [0.2, 0.5, 1, 2, 5]:                    # constant reactance
        for s in (1, -1):
            g = gamma(Z0*(r + 1j*s*xv))
            ax.plot(g.real, g.imag, color="lightgray", lw=0.8)
    ax.axhline(0, color="lightgray", lw=0.8)

st.title("Smith Chart Impedance Matching Tool")
R = st.number_input("Load resistance R (Ω)", 1.0, 1000.0, 100.0)
X = st.number_input("Load reactance X (Ω)", -1000.0, 1000.0, 50.0)
f = st.number_input("Frequency (GHz)", 0.01, 20.0, 1.0) * 1e9

ZL = R + 1j*X
sols = l_networks(ZL, Z0)
names = [", then ".join(component(k, v, f) for k, v in s) for s in sols]
i = st.radio("Matching network (from the load)", range(len(sols)),
             format_func=lambda n: names[n])

fig, ax = plt.subplots(figsize=(6, 6))
draw_grid(ax)
Z = ZL
for kind, v in sols[i]:
    t = np.linspace(0, 1, 200)
    path = Z + 1j*v*t if kind == "series" else 1/(1/Z + 1j*v*t)
    g = gamma(path)
    ax.plot(g.real, g.imag, lw=3, label=component(kind, v, f))
    Z = path[-1]
ax.plot(gamma(ZL).real, gamma(ZL).imag, "ro", ms=9, label="Load")
ax.plot(0, 0, "g*", ms=15, label="Matched (50 Ω)")
ax.set_aspect("equal"); ax.axis("off"); ax.legend(loc="upper left", fontsize=8)
st.pyplot(fig)

gL = abs(gamma(ZL))
st.write(f"VSWR before matching: **{(1+gL)/(1-gL):.2f}**")
st.write(f"Input impedance after matching: **{input_impedance(ZL, sols[i]).real:.2f} Ω**")