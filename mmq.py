"""
Ajuste de Curvas - Método dos Mínimos Quadrados (MMQ)
=====================================================
Lê os dados do teste de carga (CSV) e ajusta curvas
usando o MMQ: reta (y = ax + b) e exponencial (y = b*e^(ax)).

Exibe os passos intermediários, plota os resultados e 
permite simular a latência para novas requisições.

Uso: python mmq_ajuste.py resultados_carga_api.csv
"""

import csv
import math
import sys
import matplotlib.pyplot as plt
import numpy as np

def ler_csv(caminho):
    """Lê o CSV e retorna listas de x e y."""
    x_vals, y_vals = [], []
    with open(caminho, "r") as f:
        leitor = csv.DictReader(f)
        for linha in leitor:
            x_vals.append(float(linha["requisicoes_simultaneas"]))
            y_vals.append(float(linha["tempo_medio_ms"]))
    return x_vals, y_vals

def mmq_linear(x, y):
    n = len(x)
    soma_x = sum(x)
    soma_y = sum(y)
    soma_x2 = sum(xi ** 2 for xi in x)
    soma_xy = sum(xi * yi for xi, yi in zip(x, y))

    a = (n * soma_xy - soma_x * soma_y) / (n * soma_x2 - soma_x ** 2)
    b = (soma_y - a * soma_x) / n

    D = sum((yi - (a * xi + b)) ** 2 for xi, yi in zip(x, y))

    return a, b, D, soma_x, soma_y, soma_x2, soma_xy

def mmq_exponencial(x, y):
    """Ajusta y = b * e^(a*x) pelo MMQ (Linearização)."""
    n = len(x)
    Y = [math.log(yi) for yi in y]
    
    soma_x = sum(x)
    soma_Y = sum(Y)
    soma_x2 = sum(xi ** 2 for xi in x)
    soma_xY = sum(xi * Yi for xi, Yi in zip(x, Y))

    a = (n * soma_xY - soma_x * soma_Y) / (n * soma_x2 - soma_x ** 2)
    B = (soma_Y - a * soma_x) / n
    b = math.exp(B)

    D = sum((yi - b * math.exp(a * xi)) ** 2 for xi, yi in zip(x, y))

    return a, b, B, D, soma_x, soma_Y, soma_x2, soma_xY, Y

def plotar(x, y, a_lin, b_lin, D_lin, a_exp, b_exp, D_exp):
    """Plota os pontos e as curvas."""
    x_curva = np.linspace(min(x) * 0.8, max(x) * 1.1, 200)
    y_linear = a_lin * x_curva + b_lin
    y_exponencial = b_exp * np.exp(a_exp * x_curva)

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.scatter(x, y, color="#230b91", s=100, zorder=5, edgecolors="black", linewidths=0.8, label="Dados medidos")
    ax.plot(x_curva, y_linear, color="#3498db", linewidth=2, linestyle="--", label=f"Reta: y = {a_lin:.4f}x + {b_lin:.4f}  |  D = {D_lin:.2f}")
    ax.plot(x_curva, y_exponencial, color="#2ecc71", linewidth=2, label=f"Exponencial: y = {b_exp:.4f}·e^({a_exp:.6f}x)  |  D = {D_exp:.2f}")

    ax.set_xlabel("Requisições Simultâneas", fontsize=13)
    ax.set_ylabel("Tempo de Resposta (ms)", fontsize=13)
    ax.set_title("Ajuste de Curvas — MMQ\nTempo de Resposta vs. Carga", fontsize=14, fontweight="bold")
    ax.legend(fontsize=10, loc="upper left")
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("graph/grafico_mmq.png", dpi=150)
    print("  Gráfico salvo em: graph/grafico_mmq.png")
    plt.show()

def main():
    if len(sys.argv) > 1:
        caminho = sys.argv[1]
    else:
        caminho = "data/resultados_carga_api.csv"

    print("=" * 60)
    print("  AJUSTE DE CURVAS — MÉTODO DOS MÍNIMOS QUADRADOS")
    print("=" * 60)

    try:
        x, y = ler_csv(caminho)
    except FileNotFoundError:
        print(f"\nErro: O arquivo '{caminho}' não foi encontrado.")
        return

    # Cálculos
    a_lin, b_lin, D_lin, _, _, _, _ = mmq_linear(x, y)
    a_exp, b_exp, _, D_exp, _, _, _, _, _ = mmq_exponencial(x, y)

    print(f"\n  Arquivo: {caminho} lido com sucesso ({len(x)} pontos).")
    
    # Avaliação do melhor modelo
    melhor_modelo = "EXPONENCIAL" if D_exp < D_lin else "LINEAR"
    print(f"  Melhor ajuste detectado: Modelo {melhor_modelo}.\n")

    # Plotagem
    print("-" * 60)
    print("  AVISO: Feche a janela do gráfico para iniciar a simulação.")
    print("-" * 60)
    plotar(x, y, a_lin, b_lin, D_lin, a_exp, b_exp, D_exp)

    # Simulação interativa
    print("\n" + "=" * 60)
    print("  SIMULADOR DE LATÊNCIA")
    print("=" * 60)
    while True:
        entrada = input("\n  Digite a quantidade de requisições (ou 'sair' para encerrar): ")
        
        if entrada.strip().lower() in ("sair", "s", "q", "quit", "exit"):
            print("  Encerrando o simulador.")
            break
            
        try:
            req = float(entrada)
            lat_lin = a_lin * req + b_lin
            lat_exp = b_exp * math.exp(a_exp * req)
            
            print(f"  Resultados para {req} requisições:")
            if melhor_modelo == "LINEAR":
                print(f"  -> {lat_lin:.2f} ms | {lat_lin / 1000:.4f} s (Linear - Recomendado)")
                print(f"  -> {lat_exp:.2f} ms | {lat_exp / 1000:.4f} s (Exponencial)")
            else:
                print(f"  -> {lat_exp:.2f} ms | {lat_exp / 1000:.4f} s (Exponencial - Recomendado)")
                print(f"  -> {lat_lin:.2f} ms | {lat_lin / 1000:.4f} s (Linear)")
                
        except ValueError:
            print("  [Erro] Por favor, digite um número válido.")

if __name__ == "__main__":
    main()