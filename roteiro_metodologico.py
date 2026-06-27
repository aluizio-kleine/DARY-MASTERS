# -*- coding: utf-8 -*-
"""
Roteiro metodológico da pesquisa (qualificação / publicação de artigos).

Figura de swimlane limpa: rótulos de fase sem sobreposição, fontes ampliadas
e conexões ortogonais (somente setas verticais e horizontais, sem diagonais).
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
RAIL = COL[0]                   # trilho vertical de transição entre fases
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


def _seg(p1, p2, color=ARROW_COL, lw=2.0, linestyle="-"):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=22,
                 linewidth=lw, color=color, linestyle=linestyle,
                 shrinkA=0, shrinkB=0, zorder=5))


def hlink(a, b, color=ARROW_COL, lw=2.0):
    """Seta horizontal reta entre a (esq.) e b (dir.), na altura de a."""
    y = a[1]
    _seg((a[0] + a[2] / 2, y), (b[0] - b[2] / 2, y), color, lw)


def vlink(a, b, x=RAIL, color=ARROW_COL, lw=2.0):
    """Seta vertical reta no trilho x, do fundo de a (cima) ao topo de b (baixo)."""
    _seg((x, a[1] - a[3] / 2), (x, b[1] + b[3] / 2), color, lw)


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
# FASE 1 - Definição do tema (verde)
# ----------------------------------------------------------------------------
ax.add_patch(Circle((26, 133), 3.0, facecolor=GREEN_EDGE, edgecolor="#3f6b27",
             linewidth=2, zorder=3))
b1 = box(COL[0], 133, "Definir tema,\nproblema e objetivos",            GREEN_BOX, GREEN_EDGE)
b2 = box(COL[1], 133, "Delimitar questão de\npesquisa, justificativas", GREEN_BOX, GREEN_EDGE)
b3 = box(COL[2], 133, "Definir eixos temáticos\ne palavras-chave",      GREEN_BOX, GREEN_EDGE)
b4 = box(COL[3], 133, "Definir percurso metod.\ne estrutura da pesquisa", GREEN_BOX, GREEN_EDGE)
_seg((29, 133), (b1[0] - b1[2] / 2, 133))
hlink(b1, b2); hlink(b2, b3); hlink(b3, b4)

# ----------------------------------------------------------------------------
# FASE 2 - Revisão sistemática (azul) + Artigo 1
# ----------------------------------------------------------------------------
ax.add_patch(Rectangle((MAIN_L + 3, 104.5), GROUP_R - (MAIN_L + 3), 14.5, fill=False,
             edgecolor=BLUE_EDGE, linestyle=(0, (6, 4)), linewidth=2.0, zorder=2))
ax.text(GROUP_R, 120.3, "Refinamento iterativo (protocolo PRISMA)",
        ha="right", va="bottom", fontsize=13, fontstyle="italic", color=BLUE_EDGE, zorder=4)
r1 = box(COL[0], 111.5, "Definir descritores,\nbases e critérios\nde filtragem", BLUE_BOX, BLUE_EDGE)
r2 = box(COL[1], 111.5, "Buscar e selecionar\nartigos (Scopus,\nScienceDirect, IEEE)", BLUE_BOX, BLUE_EDGE)
r3 = box(COL[2], 111.5, "Analisar e classificar\na literatura\n(bibliom. e temática)", BLUE_BOX, BLUE_EDGE)
r4 = box(COL[3], 111.5, "Consolidar base teórica:\nMCDA-C, métodos\nhíbridos e ETO", BLUE_BOX, BLUE_EDGE)
hlink(r1, r2); hlink(r2, r3); hlink(r3, r4)
# seta tracejada de retorno (refinamento iterativo)
_seg((COL[3], 105.6), (COL[0], 105.6), color=BLUE_EDGE, lw=1.6, linestyle=(0, (5, 3)))
vlink(b1, r1)

elab = box(60, 95, "Elaborar fundamentação teórica\ne identificar lacunas científicas",
           BLUE_BOX, BLUE_EDGE, w=54, h=13)
vlink(r1, elab)
art1 = box(PROD_CX, 95, "Artigo 1\nRSL: MCDA-C, ETO\ne métodos híbridos\n(PRISMA)",
           BLUE_BAND, BLUE_EDGE, w=PROD_W, h=18)
hlink(elab, art1)

# ----------------------------------------------------------------------------
# FASE 3 - Diagnóstico organizacional (verde)
# ----------------------------------------------------------------------------
d1 = box(COL[0], 74.5, "Definir unidade de análise,\nparticipantes e\nfontes de evidência", GREEN_BOX, GREEN_EDGE)
d2 = box(COL[1], 74.5, "Coletar dados:\nentrevistas semiest.\ne análise documental", GREEN_BOX, GREEN_EDGE)
d3 = box(COL[2], 74.5, "Realizar diagnóstico:\natores, critérios,\ndificuldades e lacunas", GREEN_BOX, GREEN_EDGE)
d4 = box(COL[3], 74.5, "Analisar conteúdo:\ntriangulação com\nevidências da RSL", GREEN_BOX, GREEN_EDGE)
hlink(d1, d2); hlink(d2, d3); hlink(d3, d4)
vlink(elab, d1)

# ----------------------------------------------------------------------------
# FASE 4 - Proposição do modelo (verde -> laranja) + Artigo 2
# ----------------------------------------------------------------------------
m1 = box(COL[0], 52, "Integrar evidências da\nRSL e do diagnóstico\norganizacional", GREEN_BOX, GREEN_EDGE)
m2 = box(COL[1], 52, "Estruturar modelo\nintegrado MCDA-C\ncom métodos híbridos", GREEN_BOX, GREEN_EDGE)
m3 = box(COL[2], 52, "Definir critérios\ne pesos para avaliação\ndas propostas", ORANGE_BOX, ORANGE_EDGE)
m4 = box(COL[3], 52, "Conduzir teste\npiloto com equipe\nda empresa ETO", ORANGE_BOX, ORANGE_EDGE)
hlink(m1, m2); hlink(m2, m3); hlink(m3, m4)
vlink(d1, m1)
art2 = box(PROD_CX, 52, "Artigo 2\nDiagnóstico org.\ne modelo MCDA-C\nhíbrido proposto",
           GREEN_BAND, GREEN_EDGE, w=PROD_W, h=18)
hlink(m4, art2)

# ----------------------------------------------------------------------------
# FASE 5 - Aplicação piloto e verificação (laranja) + Artigo 3
# ----------------------------------------------------------------------------
ax.add_patch(Rectangle((MAIN_L + 3, 21.5), GROUP_R - (MAIN_L + 3), 16, fill=False,
             edgecolor=ORANGE_EDGE, linestyle=(0, (6, 4)), linewidth=2.0, zorder=2))
ax.text(GROUP_R, 38.0, "Ciclo de ajuste e refinamento do modelo",
        ha="right", va="bottom", fontsize=13, fontstyle="italic", color=ORANGE_EDGE, zorder=4)
a1 = box(COL[0], 30, "Aplicar modelo em\npropostas reais\nda empresa ETO", ORANGE_BOX, ORANGE_EDGE)
a2 = box(COL[1], 30, "Coletar percepções\ndos participantes:\nclareza e aderência", ORANGE_BOX, ORANGE_EDGE)
a3 = box(COL[2], 30, "Verificar aplicabilidade:\nrastreab., agilidade\ne qualidade decisória", ORANGE_BOX, ORANGE_EDGE)
a4 = box(COL[3], 30, "Analisar resultados,\najustar e elaborar\nconclusões", ORANGE_BOX, ORANGE_EDGE)
hlink(a1, a2); hlink(a2, a3); hlink(a3, a4)
vlink(m1, a1)
# seta tracejada de retorno (ciclo de ajuste)
_seg((COL[3], 22.7), (COL[0], 22.7), color=ORANGE_EDGE, lw=1.6, linestyle=(0, (5, 3)))

disc = box(60, 14, "Discutir contribuições, limitações\ne agenda para pesquisas futuras",
           ORANGE_BOX, ORANGE_EDGE, w=58, h=13)
vlink(a1, disc)
art3 = box(PROD_CX, 14, "Artigo 3\nVerif. aplicabilidade\ndo modelo em\nempresa ETO",
           ORANGE_BAND, ORANGE_EDGE, w=PROD_W, h=18)
hlink(disc, art3)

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
