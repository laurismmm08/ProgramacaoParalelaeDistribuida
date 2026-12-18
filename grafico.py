#Gera grafico-tempos.png (se o matplotlib estiver instalado) e sempre
#grafico-tempos.svg (sem nenhuma biblioteca extra).

import csv
import math
import os
import sys

CSV = "tempos.csv"


def ler_dados():
    if not os.path.exists(CSV):
        sys.exit(f"Nao achei {CSV} nesta pasta. Rode na pasta onde ele esta.")
    itens, tempos = [], []
    with open(CSV, newline="") as f:
        for linha in csv.DictReader(f):
            itens.append(int(linha["itens"]))
            tempos.append(float(linha["tempo_user_s"]))
    pares = sorted(zip(itens, tempos))
    return [p[0] for p in pares], [p[1] for p in pares]


def grafico_svg(itens, tempos, arquivo="grafico-tempos.svg"):
    # Grafico de linha em SVG, sem dependencias. Eixo y linear:
    # e ele que mostra o crescimento exponencial (curva "deitada"
    # no inicio e subindo de repente no final).
    largura, altura = 900, 560
    esq, dir_, topo, base = 90, 30, 40, 70
    pw, ph = largura - esq - dir_, altura - topo - base
    xmax, ymax = max(itens), max(tempos) * 1.08 or 1

    def x(n):
        return esq + pw * (n - min(itens)) / (xmax - min(itens) or 1)

    def y(t):
        return topo + ph * (1 - t / ymax)

    partes = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" '
        f'font-family="sans-serif" font-size="14">',
        f'<rect width="{largura}" height="{altura}" fill="white"/>',
        f'<text x="{largura/2}" y="24" text-anchor="middle" font-size="17" font-weight="bold">'
        "Tempo de execucao x numero de itens (capacidade 20)</text>",
    ]
    # grade horizontal + rotulos do eixo y (5 divisoes)
    for i in range(6):
        t = ymax * i / 5
        partes.append(
            f'<line x1="{esq}" y1="{y(t):.1f}" x2="{esq+pw}" y2="{y(t):.1f}" stroke="#ddd"/>'
            f'<text x="{esq-8}" y="{y(t)+4:.1f}" text-anchor="end">{t:.0f}</text>'
        )
    # rotulos do eixo x (de 3 em 3 itens)
    for n in itens:
        if n % 3 == 0 or n == max(itens):
            partes.append(
                f'<text x="{x(n):.1f}" y="{topo+ph+22}" text-anchor="middle">{n}</text>'
            )
    # eixos
    partes.append(
        f'<line x1="{esq}" y1="{topo}" x2="{esq}" y2="{topo+ph}" stroke="black"/>'
        f'<line x1="{esq}" y1="{topo+ph}" x2="{esq+pw}" y2="{topo+ph}" stroke="black"/>'
        f'<text x="{esq+pw/2}" y="{altura-12}" text-anchor="middle">Numero de itens</text>'
        f'<text x="22" y="{topo+ph/2}" text-anchor="middle" '
        f'transform="rotate(-90 22 {topo+ph/2})">Tempo user (s)</text>'
    )
    pontos = " ".join(f"{x(n):.1f},{y(t):.1f}" for n, t in zip(itens, tempos))
    partes.append(f'<polyline points="{pontos}" fill="none" stroke="#1f6feb" stroke-width="2.5"/>')
    for n, t in zip(itens, tempos):
        partes.append(f'<circle cx="{x(n):.1f}" cy="{y(t):.1f}" r="3.5" fill="#1f6feb"/>')
    partes.append("</svg>")
    with open(arquivo, "w") as f:
        f.write("\n".join(partes))
    print(f"Gerado: {arquivo}")


def grafico_png(itens, tempos, arquivo="grafico-tempos.png"):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib nao instalado: pulei o PNG (o SVG ja serve).")
        print("Se quiser o PNG:  pip install matplotlib  e rode de novo.")
        return
    plt.figure(figsize=(9, 5.6))
    plt.plot(itens, tempos, marker="o", linewidth=2)
    plt.xlabel("Numero de itens")
    plt.ylabel("Tempo user (s)")
    plt.title("Tempo de execucao x numero de itens (capacidade 20)")
    plt.xticks(range(min(itens), max(itens) + 1, 3))
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(arquivo, dpi=200)
    print(f"Gerado: {arquivo}")


if __name__ == "__main__":
    itens, tempos = ler_dados()
    print(f"Lidos {len(itens)} tamanhos: de {min(itens)} a {max(itens)} itens.")
    if max(itens) < 30:
        print(f"AVISO: ainda faltam os itens de {max(itens)+1} a 30. "
              "Este grafico e parcial; gere de novo quando a medicao terminar.")
    grafico_svg(itens, tempos)
    grafico_png(itens, tempos)