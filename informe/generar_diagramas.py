# -*- coding: utf-8 -*-
"""
Genera los diagramas del informe de mercado SIRACUSA (pivote a cafetería saludable).
Salida: informe/img/*.png
Todas las cifras de costes son ESTIMACIONES construidas sobre rangos sectoriales
verificados (ver 05-costes-apertura.md). No son cotizaciones cerradas.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

OUT = os.path.join(os.path.dirname(__file__), "img")
os.makedirs(OUT, exist_ok=True)

# Paleta sobria (perspectiva de fondo: legible, sin adornos)
COL = ["#1f3a5f", "#2e5e4e", "#a8762e", "#7a3b2e", "#4a4a4a",
       "#5b7c99", "#8a9a5b", "#b05c4a"]
CATS = ["Entrada (traspaso/lease + fianza)", "Reforma y obra",
        "Equipamiento cocina y sala", "Mobiliario",
        "Licencias y permisos", "Branding e identidad",
        "Stock inicial", "Colchón de operación"]

# --- Datos de costes de apertura (estimación sobre rangos sectoriales) ---
ESP = {  # euros
    "Austera":     [6000, 15000, 18000, 7000, 4000, 3000, 3000, 14000],
    "Equilibrada": [25000, 40000, 35000, 15000, 6000, 10000, 5000, 24000],
    "Premium":     [60000, 80000, 55000, 30000, 9000, 25000, 8000, 40000],
}
AUS = {  # AUD
    "Austera":     [12000, 60000, 45000, 12000, 10000, 5000, 5000, 21000],
    "Equilibrada": [25000, 180000, 70000, 30000, 18000, 15000, 8000, 44000],
    "Premium":     [50000, 380000, 110000, 55000, 25000, 30000, 12000, 70000],
}

def barras_apertura(data, divisa, titulo, fichero):
    escenarios = list(data.keys())
    x = np.arange(len(escenarios))
    fig, ax = plt.subplots(figsize=(10, 6.5))
    bottoms = np.zeros(len(escenarios))
    for i, cat in enumerate(CATS):
        valores = np.array([data[e][i] for e in escenarios])
        ax.bar(x, valores, bottom=bottoms, color=COL[i], label=cat, width=0.55,
               edgecolor="white", linewidth=0.5)
        bottoms += valores
    for j, e in enumerate(escenarios):
        total = sum(data[e])
        ax.text(j, total + total*0.012, f"{total:,.0f} {divisa}".replace(",", "."),
                ha="center", va="bottom", fontweight="bold", fontsize=11)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{e}" for e in escenarios], fontsize=11, fontweight="bold")
    ax.set_ylabel(f"Inversión de apertura ({divisa})")
    ax.set_title(titulo, fontsize=13, fontweight="bold", pad=14)
    ax.legend(loc="upper left", fontsize=8.2, framealpha=0.95)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.5, 0.005,
             "Estimación sobre rangos sectoriales verificados. No es cotización cerrada.",
             ha="center", fontsize=8, style="italic", color="#555")
    fig.tight_layout(rect=[0, 0.02, 1, 1])
    fig.savefig(os.path.join(OUT, fichero), dpi=140)
    plt.close(fig)

barras_apertura(ESP, "EUR", "Costes de apertura — ESPAÑA (3 escenarios)",
                "costes_apertura_espana.png")
barras_apertura(AUS, "AUD", "Costes de apertura — AUSTRALIA (3 escenarios)",
                "costes_apertura_australia.png")

# --- Comparativa de ciudades (scoring 1-5 sobre criterios obligatorios) ---
ciudades = ["Valencia", "Málaga", "Palma", "Gold Coast", "Melbourne"]
criterios = ["Densidad", "Estilo de vida\nsaludable", "Población\neuropea ext.",
             "Flujo\nturístico", "Coste local\n(inverso)", "Competencia\n(hueco)"]
# 5 = mejor. "Coste local (inverso)": 5 = más barato. "Competencia": 5 = más hueco.
scores = np.array([
    [4, 4, 4, 4, 4, 3],  # Valencia
    [4, 4, 5, 5, 4, 3],  # Málaga
    [3, 3, 5, 5, 2, 4],  # Palma
    [3, 5, 3, 5, 3, 2],  # Gold Coast
    [5, 4, 3, 4, 2, 1],  # Melbourne
])
fig, ax = plt.subplots(figsize=(10, 5.2))
im = ax.imshow(scores, cmap="YlGnBu", vmin=1, vmax=5, aspect="auto")
ax.set_xticks(range(len(criterios)))
ax.set_xticklabels(criterios, fontsize=9)
ax.set_yticks(range(len(ciudades)))
ax.set_yticklabels(ciudades, fontsize=11, fontweight="bold")
for i in range(len(ciudades)):
    for j in range(len(criterios)):
        ax.text(j, i, scores[i, j], ha="center", va="center",
                color="black" if scores[i, j] < 4 else "white", fontweight="bold")
totales = scores.sum(axis=1)
for i, t in enumerate(totales):
    ax.text(len(criterios)-0.4, i, f"  Σ={t}", va="center", fontsize=10,
            fontweight="bold", color="#1f3a5f")
ax.set_title("Comparativa de ciudades candidatas (1=débil · 5=fuerte)",
             fontsize=13, fontweight="bold", pad=12)
cbar = fig.colorbar(im, ax=ax, shrink=0.7)
cbar.set_label("Puntuación")
fig.text(0.5, 0.005, "Puntuación cualitativa del analista sobre criterios obligatorios del brief.",
         ha="center", fontsize=8, style="italic", color="#555")
fig.tight_layout(rect=[0, 0.03, 1, 1])
fig.savefig(os.path.join(OUT, "comparativa_ciudades.png"), dpi=140)
plt.close(fig)

# --- Punto de equilibrio (España, escenario Equilibrada) ---
# Supuestos declarados en 06-dafo-unit-economics.md
ticket = 16.0                 # EUR ticket medio (bebida en vaso + plato)
margen_contribucion = 0.66    # 1 - food cost 34%
contrib_ticket = ticket * margen_contribucion  # ~10,6 EUR
fijos_caja = 8000             # EUR/mes sin coste de oportunidad de founders
fijos_total = 12500           # EUR/mes incluyendo coste de oportunidad founders
tickets = np.arange(0, 2200, 50)
ingresos = tickets * ticket
coste_caja = fijos_caja + tickets * (ticket * (1 - margen_contribucion))
coste_total = fijos_total + tickets * (ticket * (1 - margen_contribucion))
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(tickets, ingresos, color="#2e5e4e", lw=2.4, label="Ingresos")
ax.plot(tickets, coste_caja, color="#a8762e", lw=2.2, label="Coste total (solo caja)")
ax.plot(tickets, coste_total, color="#7a3b2e", lw=2.2, ls="--",
        label="Coste total (incl. coste oportunidad founders)")
be_caja = fijos_caja / contrib_ticket
be_total = fijos_total / contrib_ticket
for be, c, txt in [(be_caja, "#a8762e", f"PE caja\n{be_caja:.0f}/mes\n≈{be_caja/26:.0f}/día"),
                   (be_total, "#7a3b2e", f"PE pleno\n{be_total:.0f}/mes\n≈{be_total/26:.0f}/día")]:
    ax.axvline(be, color=c, ls=":", alpha=0.8)
    ax.scatter([be], [be*ticket], color=c, zorder=5)
    ax.annotate(txt, (be, be*ticket), textcoords="offset points",
                xytext=(8, -38), fontsize=9, color=c, fontweight="bold")
ax.set_xlabel("Tickets servidos / mes")
ax.set_ylabel("EUR / mes")
ax.set_title("Punto de equilibrio — España, escenario Equilibrada (estimación)",
             fontsize=13, fontweight="bold", pad=12)
ax.legend(loc="upper left", fontsize=9)
ax.grid(alpha=0.25)
ax.set_axisbelow(True)
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.5, 0.005,
         "Ticket 16 € · food cost 34 % · fijos caja 8.000 €/mes · 26 días operativos. Estimación.",
         ha="center", fontsize=8, style="italic", color="#555")
fig.tight_layout(rect=[0, 0.02, 1, 1])
fig.savefig(os.path.join(OUT, "punto_equilibrio.png"), dpi=140)
plt.close(fig)

# --- Cascada de margen por ticket (de dónde sale el dinero) ---
fig, ax = plt.subplots(figsize=(9.5, 5.6))
labels = ["PVP\nticket", "Food\ncost", "Personal\n(prorrata)", "Ocupación\n(prorrata)",
          "Otros\nfijos", "Beneficio\noperativo"]
ticket_v = 16.0
food = -ticket_v * 0.34
personal = -ticket_v * 0.22
ocup = -ticket_v * 0.12
otros = -ticket_v * 0.13
beneficio = ticket_v + food + personal + ocup + otros
vals = [ticket_v, food, personal, ocup, otros, beneficio]
cum = [0]
for v in vals[1:-1]:
    cum.append(cum[-1] + v)
starts = [0, ticket_v + food, ticket_v + food + personal,
          ticket_v + food + personal + ocup, 0]
heights = [ticket_v, -food, -personal, -ocup, -otros]
bottoms = [0, ticket_v + food, ticket_v + food + personal,
           ticket_v + food + personal + ocup,
           ticket_v + food + personal + ocup + otros]
colors_w = ["#1f3a5f", "#7a3b2e", "#7a3b2e", "#7a3b2e", "#7a3b2e"]
for i in range(5):
    ax.bar(i, heights[i], bottom=bottoms[i], color=colors_w[i], width=0.6,
           edgecolor="white")
ax.bar(5, beneficio, color="#2e5e4e", width=0.6, edgecolor="white")
centros_y = [ticket_v/2,
             bottoms[1] + heights[1]/2,
             bottoms[2] + heights[2]/2,
             bottoms[3] + heights[3]/2,
             bottoms[4] + heights[4]/2,
             beneficio/2]
for i, v in enumerate(vals):
    ax.text(i, centros_y[i],
            f"{v:+.1f} €" if i > 0 else f"{v:.1f} €",
            ha="center", va="center", color="white", fontweight="bold", fontsize=9)
ax.set_xticks(range(6))
ax.set_xticklabels(labels, fontsize=9)
ax.set_ylabel("EUR por ticket")
ax.set_title("Cascada de margen por ticket medio — España (estimación)",
             fontsize=13, fontweight="bold", pad=12)
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.5, 0.005,
         "Ticket 16 €. Personal/ocupación/otros prorrateados a volumen objetivo. Estimación del analista.",
         ha="center", fontsize=8, style="italic", color="#555")
fig.tight_layout(rect=[0, 0.02, 1, 1])
fig.savefig(os.path.join(OUT, "cascada_margen.png"), dpi=140)
plt.close(fig)

print("Diagramas generados en", OUT)
for f in sorted(os.listdir(OUT)):
    print(" -", f)
