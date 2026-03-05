"""
Interpolação Polinomial - Método de Lagrange
=============================================
Pede os pontos ao usuário, calcula o polinômio
interpolador de Lagrange, plota o gráfico e
permite estimar valores intermediários.

Uso: python lagrange.py
"""

import matplotlib.pyplot as plt
import numpy as np


def calcular_Li(x, i, x_pontos):
    """
    Calcula L_i(x) de Lagrange.
    
    L_i(x) = Produtório de (x - x_j) / (x_i - x_j), para j != i
    """
    Li = 1.0
    xi = x_pontos[i]
    for j, xj in enumerate(x_pontos):
        if j != i:
            Li *= (x - xj) / (xi - xj)
    return Li


def lagrange(x, x_pontos, y_pontos):
    """
    Calcula P(x) usando a fórmula de Lagrange.
    
    P(x) = Soma de L_i(x) * f(x_i), para i = 0, 1, ..., n
    """
    resultado = 0.0
    for i in range(len(x_pontos)):
        resultado += calcular_Li(x, i, x_pontos) * y_pontos[i]
    return resultado


def ler_pontos():
    """Pede ao usuário os pontos (x, y)."""
    print("\n  Quantos pontos você tem?")
    n = int(input("  n = "))

    x_pontos = []
    y_pontos = []

    print(f"\n  Digite os {n} pontos:")
    for i in range(n):
        print(f"\n  Ponto {i}:")
        x = float(input(f"    x_{i} = "))
        y = float(input(f"    f(x_{i}) = "))
        x_pontos.append(x)
        y_pontos.append(y)

    return x_pontos, y_pontos


def mostrar_tabela(x_pontos, y_pontos):
    """Exibe os pontos em formato de tabela."""
    print(f"\n  {'i':>4} | {'x_i':>10} | {'f(x_i)':>10}")
    print(f"  {'-'*4}-+-{'-'*10}-+-{'-'*10}")
    for i, (x, y) in enumerate(zip(x_pontos, y_pontos)):
        print(f"  {i:>4} | {x:>10.4f} | {y:>10.4f}")


def mostrar_Li_detalhado(x_val, x_pontos, y_pontos):
    """Mostra o cálculo detalhado de cada L_i(x) para um valor x."""
    print(f"\n  Cálculo detalhado para x = {x_val}:\n")
    soma = 0.0
    for i in range(len(x_pontos)):
        Li = calcular_Li(x_val, i, x_pontos)
        parcela = Li * y_pontos[i]
        soma += parcela
    print(f"\n    P({x_val}) = {soma:.6f} ms")
    return soma


def plotar(x_pontos, y_pontos, pontos_interpolados):
    """Plota os pontos originais, a curva e os pontos interpolados."""
    # Gerar curva suave
    margem = (max(x_pontos) - min(x_pontos)) * 0.1
    x_curva = np.linspace(min(x_pontos) - margem, max(x_pontos) + margem, 500)
    y_curva = [lagrange(xi, x_pontos, y_pontos) for xi in x_curva]

    grau = len(x_pontos) - 1

    fig, ax = plt.subplots(figsize=(10, 6))

    # Curva interpoladora
    ax.plot(x_curva, y_curva, color="#3498db", linewidth=2,
            label=f"Polinômio de Lagrange (grau {grau})")

    # Pontos originais
    ax.scatter(x_pontos, y_pontos, color="#e74c3c", s=100, zorder=5,
               edgecolors="black", linewidths=0.8,
               label="Pontos conhecidos")

    # Pontos interpolados
    if pontos_interpolados:
        x_interp = [p[0] for p in pontos_interpolados]
        y_interp = [p[1] for p in pontos_interpolados]
        ax.scatter(x_interp, y_interp, color="#2ecc71", s=120, zorder=5,
                   marker="D", edgecolors="black", linewidths=0.8,
                   label="Pontos interpolados")

        # Linhas tracejadas até os eixos
        for xi, yi in pontos_interpolados:
            ax.plot([xi, xi], [ax.get_ylim()[0], yi],
                    color="#2ecc71", linestyle=":", alpha=0.5)
            ax.plot([ax.get_xlim()[0], xi], [yi, yi],
                    color="#2ecc71", linestyle=":", alpha=0.5)

    ax.set_xlabel("x", fontsize=13)
    ax.set_ylabel("f(x)", fontsize=13)
    ax.set_title(f"Interpolação Polinomial — Método de Lagrange (grau {grau})",
                 fontsize=14, fontweight="bold")
    ax.legend(fontsize=10, loc="best")
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("graph/grafico_lagrange.png", dpi=150)
    print("\n  Gráfico salvo em: graph/grafico_lagrange.png")
    plt.show()


def main():
    print("=" * 55)
    print("  INTERPOLAÇÃO POLINOMIAL — MÉTODO DE LAGRANGE")
    print("=" * 55)

    # Entrada dos pontos
    x_pontos, y_pontos = ler_pontos()
    grau = len(x_pontos) - 1

    mostrar_tabela(x_pontos, y_pontos)
    print(f"\n  Grau do polinômio interpolador: {grau}")

    # Loop para interpolar valores
    pontos_interpolados = []

    while True:
        print("\n" + "-" * 55)
        print("  Digite um valor de x para interpolar")
        print("  (ou 'sair' para plotar o gráfico e encerrar)")

        entrada = input("\n  x = ")

        if entrada.strip().lower() in ("sair", "s", "q", "quit", "exit"):
            break

        try:
            x_val = float(entrada)
        except ValueError:
            print("  Valor inválido. Digite um número.")
            continue

        # Verificar se está no intervalo (aviso, não bloqueio)
        if x_val < min(x_pontos) or x_val > max(x_pontos):
            print(f"\n  ATENÇÃO: x = {x_val} está FORA do intervalo "
                  f"[{min(x_pontos)}, {max(x_pontos)}].")
            print("  Isso é extrapolação, não interpolação!")
            break

        # Calcular e mostrar detalhes
        resultado = mostrar_Li_detalhado(x_val, x_pontos, y_pontos)
        pontos_interpolados.append((x_val, resultado))

    # Plotar gráfico final
    if x_pontos:
        plotar(x_pontos, y_pontos, pontos_interpolados)

    print("\n  Fim! Até a próxima.")


if __name__ == "__main__":
    main()