# -*- coding: utf-8 -*-
"""
Roteiro metodológico da pesquisa (qualificação / publicação de artigos).

Gera uma figura de swimlane limpa, sem texto sobreposto e com fontes grandes.
Saídas: roteiro_metodologico.png (alta resolução) e .pdf (vetorial).
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle

plt.rcParams["font.family"] = "DejaVu Sans"

# ----------------------------------------------------------------------------
# Paleta
# ----------------------------------------------------------------------------
BLUE_BAND   = "#EAF1FB"; BLUE_BOX   = "#C9DAF1"; BLUE_EDGE   = "#3C6EB4"
GREEN_BAND  = "#EAF5E6"; GREEN_BOX  = "#D9EAD3"; GREEN_EDGE  = "#5C9A3C"
ORANGE_BAND = "#FCEFE0"; ORANGE_BOX = "#FCE2C6"; ORANGE_EDGE = "#D98423"
GREY_TEXT   = "#222222"
ARROW_COL   = "#3a3a3a"

# ----------------------------------------------------------------------------
# Geometria base (unidades de dados) -- eixo y normal: y maior = topo
# ----------------------------------------------------------------------------
X0, X1 = 0, 210
Y0, Y1 = 0, 158

MAIN_L, MAIN_R = 23, 202
COL = [46, 82, 118, 154]        # centros das 4 colunas de caixas
BW, BH = 30, 13
PROD_CX, PROD_W = 188, 28
GROUP_R = 170                   # borda direita das caixas tracejadas

# Bandas de fase (de cima para baixo): (rótulo, y_base, y_topo, cor)
BANDS = [
    ("Definição do tema\ne do problema",            124, 142, BLUE_BAND),
    ("Revisão sistemática\nda base teórica",         86, 124, BLUE_BAND),
    ("Diagnóstico das práticas\norganizacionais",    63,  86, GREEN_BAND),
    ("Proposição do\nmodelo MCDA-C",                 36,  63, GREEN_BAND),
    ("Aplicação piloto\ne verificação",               4,  36, ORANGE_BAND),
]

fig, ax = plt.subplots(figsize=(21, 15))
ax.set_xlim(X0, X1); ax.set_ylim(Y0, Y1)
ax.set_aspect("equal"); ax.axis("off")


# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
def box(cx, cy, text, fill, edge, w=BW, h=BH, fs=12.5, italic=False, bold=True,
        lw=1.8, text_color=GREY_TEXT):
    p = FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                       boxstyle="round,pad=0.02,rounding_size=2.2", linewidth=lw,
                       facecolor=fill, edgecolor=edge, zorder=3)
    ax.add_patch(p)
    ax.text(cx, cy, text, ha="center", va="center",
            fontsize=fs, color=text_color, zorder=4,
            fontweight=("bold" if bold else "normal"),
            fontstyle=("italic" if italic else "normal"), linespacing=1.15)
    return (cx, cy, w, h)


def dashed_group(x_l, x_r, y_b, y_t, edge, label):
    ax.add_patch(Rectangle((x_l, y_b), x_r - x_l, y_t - y_b, fill=False,
                 edgecolor=edge, linestyle=(0, (6, 4)), linewidth=2.0, zorder=2))
    ax.text(x_l + 3, y_t + 1.2, label, ha="left", va="bottom",
            fontsize=13, fontstyle="italic", color=edge, zorder=4)


def arrow(a, b, color=ARROW_COL, lw=2.0, rad=0.0):
    (ax_, ay, aw, ah) = a
    (bx_, by, bw, bh) = b
    if abs(bx_ - ax_) >= abs(by - ay):           # ligação horizontal
        if bx_ > ax_:
            start = (ax_ + aw / 2, ay); end = (bx_ - bw / 2, by)
        else:
            start = (ax_ - aw / 2, ay); end = (bx_ + bw / 2, by)
    else:                                        # ligação vertical
        if by > ay:
            start = (ax_, ay + ah / 2); end = (bx_, by - bh / 2)
        else:
            start = (ax_, ay - ah / 2); end = (bx_, by + bh / 2)
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=22,
                 linewidth=lw, color=color, connectionstyle=f"arc3,rad={rad}", zorder=5))


# ----------------------------------------------------------------------------
# Fundo: bandas de fase + rótulos verticais (sem sobreposição)
# ----------------------------------------------------------------------------
for name, yb, yt, color in BANDS:
    ax.add_patch(Rectangle((MAIN_L, yb), MAIN_R - MAIN_L, yt - yb,
                 facecolor=color, edgecolor="#FFFFFF", linewidth=1.2, zorder=0))
    ax.text(16.5, (yb + yt) / 2, name, ha="center", va="center", rotation=90,
            fontsize=13, fontweight="bold", color="#33424F", zorder=1, linespacing=1.0)

# separadores sutis entre os 3 artigos
third = (MAIN_R - MAIN_L) / 3
for k in (1, 2):
    xk = MAIN_L + third * k
    ax.plot([xk, xk], [4, 142], color="#FFFFFF", linewidth=2.4, zorder=0.5)

# faixas externas
ax.add_patch(Rectangle((4, 4), 6, 138, facecolor="#B7C7D6", edgecolor="none", zorder=0))
ax.text(7, 73, "Processo de desenvolvimento da pesquisa", ha="center", va="center",
        rotation=90, fontsize=14, fontweight="bold", color="#2B3A47", zorder=1)
ax.add_patch(Rectangle((203, 4), 6, 138, facecolor="#B7C7D6", edgecolor="none", zorder=0))
ax.text(206, 73, "Produtos científicos (artigos encadeados)", ha="center", va="center",
        rotation=90, fontsize=14, fontweight="bold", color="#2B3A47", zorder=1)

# ----------------------------------------------------------------------------
# Cabeçalho: 3 chips de artigo
# ----------------------------------------------------------------------------
headers = [
    ("Artigo 1 – Revisão Sistemática da Literatura",  BLUE_BAND,   BLUE_EDGE),
    ("Artigo 2 – Diagnóstico e Proposição do Modelo", GREEN_BAND,  GREEN_EDGE),
    ("Artigo 3 – Aplicação Piloto e Verificação",     ORANGE_BAND, ORANGE_EDGE),
]
for i, (txt, fill, edge) in enumerate(headers):
    cx = MAIN_L + third * (i + 0.5)
    box(cx, 147, txt, fill, edge, w=third - 3, h=7.5, fs=13, lw=1.8)

# ----------------------------------------------------------------------------
# FASE 1 - Definição do tema (azul)
# ----------------------------------------------------------------------------
ax.add_patch(Circle((30, 133), 4.2, facecolor=GREEN_EDGE, edgecolor="#3f6b27",
             linewidth=2, zorder=3))
b1 = box(COL[0], 133, "Definir tema,\nproblema e objetivos",            GREEN_BOX, GREEN_EDGE)
b2 = box(COL[1], 133, "Delimitar questão de\npesquisa, justificativas", GREEN_BOX, GREEN_EDGE)
b3 = box(COL[2], 133, "Definir eixos temáticos\ne palavras-chave",      GREEN_BOX, GREEN_EDGE)
b4 = box(COL[3], 133, "Definir percurso metod.\ne estrutura da pesquisa", GREEN_BOX, GREEN_EDGE)
arrow((30, 133, 8.4, 8.4), b1); arrow(b1, b2); arrow(b2, b3); arrow(b3, b4)

# ----------------------------------------------------------------------------
# FASE 2 - Revisão sistemática (azul) + Artigo 1
# ----------------------------------------------------------------------------
dashed_group(MAIN_L + 3, GROUP_R, 105, 118, BLUE_EDGE,
             "Refinamento iterativo (protocolo PRISMA)")
r1 = box(COL[0], 111.5, "Definir descritores,\nbases e critérios\nde filtragem", BLUE_BOX, BLUE_EDGE)
r2 = box(COL[1], 111.5, "Buscar e selecionar\nartigos (Scopus,\nScienceDirect, IEEE)", BLUE_BOX, BLUE_EDGE)
r3 = box(COL[2], 111.5, "Analisar e classificar\na literatura\n(bibliom. e temática)", BLUE_BOX, BLUE_EDGE)
r4 = box(COL[3], 111.5, "Consolidar base teórica:\nMCDA-C, métodos\nhíbridos e ETO", BLUE_BOX, BLUE_EDGE)
arrow(r1, r2); arrow(r2, r3); arrow(r3, r4)
arrow(b1, r1)

elab = box(70, 95, "Elaborar fundamentação teórica\ne identificar lacunas científicas",
           BLUE_BOX, BLUE_EDGE, w=54, h=13)
arrow(r1, elab)
art1 = box(PROD_CX, 95, "Artigo 1\nRSL: MCDA-C, ETO\ne métodos híbridos\n(PRISMA)",
           BLUE_BAND, BLUE_EDGE, w=PROD_W, h=18)
arrow(elab, art1)

# ----------------------------------------------------------------------------
# FASE 3 - Diagnóstico organizacional (verde)
# ----------------------------------------------------------------------------
d1 = box(COL[0], 74.5, "Definir unidade de análise,\nparticipantes e\nfontes de evidência", GREEN_BOX, GREEN_EDGE)
d2 = box(COL[1], 74.5, "Coletar dados:\nentrevistas semiest.\ne análise documental", GREEN_BOX, GREEN_EDGE)
d3 = box(COL[2], 74.5, "Realizar diagnóstico:\natores, critérios,\ndificuldades e lacunas", GREEN_BOX, GREEN_EDGE)
d4 = box(COL[3], 74.5, "Analisar conteúdo:\ntriangulação com\nevidências da RSL", GREEN_BOX, GREEN_EDGE)
arrow(d1, d2); arrow(d2, d3); arrow(d3, d4)
arrow(elab, d1)

# ----------------------------------------------------------------------------
# FASE 4 - Proposição do modelo (verde -> laranja) + Artigo 2
# ----------------------------------------------------------------------------
m1 = box(COL[0], 52, "Integrar evidências da\nRSL e do diagnóstico\norganizacional", GREEN_BOX, GREEN_EDGE)
m2 = box(COL[1], 52, "Estruturar modelo\nintegrado MCDA-C\ncom métodos híbridos", GREEN_BOX, GREEN_EDGE)
m3 = box(COL[2], 52, "Definir critérios\ne pesos para avaliação\ndas propostas", ORANGE_BOX, ORANGE_EDGE)
m4 = box(COL[3], 52, "Conduzir teste\npiloto com equipe\nda empresa ETO", ORANGE_BOX, ORANGE_EDGE)
arrow(m1, m2); arrow(m2, m3); arrow(m3, m4)
arrow(d4, m4)
art2 = box(PROD_CX, 50, "Artigo 2\nDiagnóstico org.\ne modelo MCDA-C\nhíbrido proposto",
           GREEN_BAND, GREEN_EDGE, w=PROD_W, h=18)
arrow(m4, art2)

# ----------------------------------------------------------------------------
# FASE 5 - Aplicação piloto e verificação (laranja) + Artigo 3
# ----------------------------------------------------------------------------
dashed_group(MAIN_L + 3, GROUP_R, 24, 35, ORANGE_EDGE,
             "Ciclo de ajuste e refinamento do modelo")
a1 = box(COL[0], 30, "Aplicar modelo em\npropostas reais\nda empresa ETO", ORANGE_BOX, ORANGE_EDGE)
a2 = box(COL[1], 30, "Coletar percepções\ndos participantes:\nclareza e aderência", ORANGE_BOX, ORANGE_EDGE)
a3 = box(COL[2], 30, "Verificar aplicabilidade:\nrastreab., agilidade\ne qualidade decisória", ORANGE_BOX, ORANGE_EDGE)
a4 = box(COL[3], 30, "Analisar resultados,\najustar e elaborar\nconclusões", ORANGE_BOX, ORANGE_EDGE)
arrow(a1, a2); arrow(a2, a3); arrow(a3, a4)
arrow(m1, a1)
# seta tracejada de retorno (ciclo)
ax.add_patch(FancyArrowPatch((COL[3], 24.3), (COL[0], 24.3), arrowstyle="-|>",
             mutation_scale=20, linewidth=1.8, color=ORANGE_EDGE,
             connectionstyle="arc3,rad=0.0", linestyle=(0, (5, 3)), zorder=4))

disc = box(72, 14, "Discutir contribuições, limitações\ne agenda para pesquisas futuras",
           ORANGE_BOX, ORANGE_EDGE, w=58, h=13)
arrow(a1, disc)
art3 = box(PROD_CX, 14, "Artigo 3\nVerif. aplicabilidade\ndo modelo em\nempresa ETO",
           ORANGE_BAND, ORANGE_EDGE, w=PROD_W, h=18)
arrow(disc, art3); arrow(a4, art3, rad=-0.18)

# ----------------------------------------------------------------------------
# Título e fonte
# ----------------------------------------------------------------------------
ax.text((X0 + X1) / 2, 156, "Figura – Roteiro metodológico da pesquisa",
        ha="center", va="center", fontsize=22, fontweight="bold", color="#1f2d3a")
ax.text((X0 + X1) / 2, 1.0, "Fonte: Elaboração própria.",
        ha="center", va="bottom", fontsize=13, color="#444444")

plt.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
fig.savefig("roteiro_metodologico.png", dpi=200, bbox_inches="tight", facecolor="white")
fig.savefig("roteiro_metodologico.pdf", bbox_inches="tight", facecolor="white")
print("ok")
