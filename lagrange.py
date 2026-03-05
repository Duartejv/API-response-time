"""
Interpolação Polinomial - Método de Lagrange
=============================================
Pede os pontos ao usuário, calcula o polinômio
interpolador de Lagrange (exibindo o passo a passo algébrico),
plota o gráfico e permite estimar valores intermediários.

Uso: python lagrange.py
"""

import matplotlib.pyplot as plt
import numpy as np


def calcular_Li(x, i, x_pontos):
    """
    Calcula L_i(x) de Lagrange.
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


def exibir_passo_a_passo_lagrange(x_pontos, y_pontos):
    """
    Exibe a formulação algébrica dos polinômios L_i(x) e de P(x),
    assemelhando-se à didática apresentada no material de estudo.
    """
    n = len(x_pontos)
    grau = n - 1
    
    print("\n" + "=" * 55)
    print("  CONSTRUÇÃO DO POLINÔMIO (Passo a Passo)")
    print("=" * 55)

    termos_Px = []

    for i in range(n):
        xi = x_pontos[i]
        yi = y_pontos[i]

        num_fatores = []
        den_fatores = []
        den_valor = 1.0

        for j in range(n):
            if i != j:
                xj = x_pontos[j]
                
                # Formatando o numerador: (x - x_j)
                sinal_num = "-" if xj >= 0 else "+"
                num_fatores.append(f"(x {sinal_num} {abs(xj):.4g})")

                # Formatando o denominador: (x_i - x_j)
                sinal_den = "-" if xj >= 0 else "+"
                den_fatores.append(f"({xi:.4g} {sinal_den} {abs(xj):.4g})")

                # Calculando o valor real do denominador
                den_valor *= (xi - xj)

        num_str = "".join(num_fatores)
        den_str = "".join(den_fatores)

        # Exibe as fórmulas no estilo de fração
        print(f"\n  L_{i}(x) = {num_str}")
        print(f"         {'-' * len(num_str)}")
        print(f"         {den_str}")
        print(f"         = {num_str} / ({den_valor:.4g})")

        # Guarda o termo para a equação final
        sinal_yi = "" if yi >= 0 else "-"
        termos_Px.append(f"[{yi:.4g} * L_{i}(x)]")

    print("\n  Polinômio Final P(x):")
    print(f"  P_{grau}(x) = {' + '.join(termos_Px)}")


def mostrar_Li_detalhado(x_val, x_pontos, y_pontos):
    """Mostra o cálculo detalhado de cada L_i(x) para um valor numérico x."""
    print(f"\n  Avaliando para x = {x_val}:\n")
    soma = 0.0
    for i in range(len(x_pontos)):
        Li = calcular_Li(x_val, i, x_pontos)
        parcela = Li * y_pontos[i]
        print(f"    L_{i}({x_val}) = {Li:.6f}  ->  Termo {i}: {parcela:.6f}")
        soma += parcela
    print(f"\n    P({x_val}) = {soma:.6f}")
    return soma


def plotar(x_pontos, y_pontos, pontos_interpolados):
    """Plota os pontos originais, a curva e os pontos interpolados."""
    margem = (max(x_pontos) - min(x_pontos)) * 0.1
    if margem == 0: margem = 1
    
    x_curva = np.linspace(min(x_pontos) - margem, max(x_pontos) + margem, 500)
    y_curva = [lagrange(xi, x_pontos, y_pontos) for xi in x_curva]

    grau = len(x_pontos) - 1

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(x_curva, y_curva, color="#3498db", linewidth=2,
            label=f"Polinômio de Lagrange (grau {grau})")

    ax.scatter(x_pontos, y_pontos, color="#e74c3c", s=100, zorder=5,
               edgecolors="black", linewidths=0.8,
               label="Pontos conhecidos")

    if pontos_interpolados:
        x_interp = [p[0] for p in pontos_interpolados]
        y_interp = [p[1] for p in pontos_interpolados]
        ax.scatter(x_interp, y_interp, color="#2ecc71", s=120, zorder=5,
                   marker="D", edgecolors="black", linewidths=0.8,
                   label="Pontos interpolados")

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
    try:
        plt.savefig("grafico_lagrange.png", dpi=150)
        print("\n  Gráfico salvo como: grafico_lagrange.png")
    except Exception as e:
        print(f"\n  Aviso: Não foi possível salvar o gráfico automaticamente ({e})")
    plt.show()


def main():
    print("=" * 55)
    print("  INTERPOLAÇÃO POLINOMIAL — MÉTODO DE LAGRANGE")
    print("=" * 55)

    x_pontos, y_pontos = ler_pontos()
    
    if len(x_pontos) < 2:
        print("\n  Você precisa de pelo menos 2 pontos para interpolar!")
        return

    grau = len(x_pontos) - 1

    mostrar_tabela(x_pontos, y_pontos)
    print(f"\n  Grau do polinômio interpolador: {grau}")
    
    # Exibe a formulação algébrica, igual aos exemplos do PDF
    exibir_passo_a_passo_lagrange(x_pontos, y_pontos)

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

        if x_val < min(x_pontos) or x_val > max(x_pontos):
            print(f"\n  ATENÇÃO: x = {x_val} está FORA do intervalo "
                  f"[{min(x_pontos)}, {max(x_pontos)}].")
            print("  Isso é extrapolação, não interpolação!")

        resultado = mostrar_Li_detalhado(x_val, x_pontos, y_pontos)
        pontos_interpolados.append((x_val, resultado))

    if x_pontos:
        plotar(x_pontos, y_pontos, pontos_interpolados)

    print("\n  Fim! Até a próxima.")


if __name__ == "__main__":
    main()