"""
Teste de Carga Simples para APIs
================================
Mede o tempo médio de resposta de uma API variando
o número de requisições simultâneas.
"""

import requests
import time
import csv
import os
from concurrent.futures import ThreadPoolExecutor, as_completed

# ============================================================
# CONFIGURAÇÃO
# ============================================================

# API pública gratuita (não precisa de cadastro)
URL = "https://jsonplaceholder.typicode.com/posts/1"

# Quantidades de requisições simultâneas para testar
CARGAS = [5,10,20,30,40,50,60,70,80,90,100,110,120,130,140,150,160,170,180,190,200]
# Quantas vezes repetir cada teste (para calcular a média final por carga)
REPETICOES = 5

# Timeouts e pausas
TIMEOUT_REQ = 20          # timeout de cada request (segundos)
PAUSA_ENTRE_CARGAS = 0.5    # pausa entre cargas (segundos)

# Arquivos de saída
CSV_DETALHADO = "data/resultados_carga_api.csv"
CSV_RESUMO = "data/resultados_carga_api_media.csv"

# ============================================================


def fazer_requisicao(url: str) -> float:
    """Faz uma requisição GET e retorna o tempo em milissegundos."""
    inicio = time.time()
    try:
        response = requests.get(url, timeout=TIMEOUT_REQ)
        response.raise_for_status()
    except Exception:
        # Se der erro/timeout, ainda registramos o tempo gasto até o erro
        pass
    fim = time.time()
    return (fim - inicio) * 1000.0  # ms


def testar_carga(url: str, n_simultaneas: int) -> float:
    """Dispara n requisições simultâneas e retorna o tempo médio em ms."""
    tempos = []
    with ThreadPoolExecutor(max_workers=n_simultaneas) as executor:
        futuros = [executor.submit(fazer_requisicao, url) for _ in range(n_simultaneas)]
        for futuro in as_completed(futuros):
            tempos.append(futuro.result())
    return sum(tempos) / len(tempos)


def main():
    print("=" * 55)
    print("  TESTE DE CARGA - Tempo de Resposta de API")
    print("=" * 55)
    print(f"\n  API testada: {URL}")
    print(f"  Repetições por carga: {REPETICOES}")
    print(f"  Cargas testadas: {CARGAS}")
    print(f"  CSV detalhado: {CSV_DETALHADO}")
    print(f"  CSV resumo:    {CSV_RESUMO}\n")
    print("-" * 55)

    # Guarda TODOS os testes (cada repetição por carga)
    resultados_detalhados = []  # (requisicoes_simultaneas, repeticao, tempo_medio_ms)

    # Guarda a MÉDIA FINAL por carga (para a tabela final e CSV resumo)
    resultados_resumo = []      # (requisicoes_simultaneas, tempo_medio_ms)

    for carga in CARGAS:
        medias_repeticoes = []

        for r in range(REPETICOES):
            media = testar_carga(URL, carga)
            medias_repeticoes.append(media)

            # salva CADA repetição no detalhado
            resultados_detalhados.append((carga, r + 1, round(media, 1)))

            print(f"  Carga {carga:>3} req | Repetição {r + 1} | Média: {media:.1f} ms")

        media_final = sum(medias_repeticoes) / len(medias_repeticoes)
        resultados_resumo.append((carga, round(media_final, 1)))

        print(f"  >>> MÉDIA FINAL para {carga} req: {media_final:.1f} ms")
        print("-" * 55)

        # Pausa entre cargas para não sobrecarregar a API
        time.sleep(PAUSA_ENTRE_CARGAS)

    # Exibir tabela final (com a média final por carga)
    print("\n" + "=" * 55)
    print("  TABELA FINAL (copie para sua apresentação)")
    print("=" * 55)
    print(f"\n  {'Req. Simultâneas':>18} | {'Tempo Médio (ms)':>16}")
    print(f"  {'-' * 18}-+-{'-' * 16}")
    for carga, tempo in resultados_resumo:
        print(f"  {carga:>18} | {tempo:>16}")

    # Salvar CSV DETALHADO (todos os testes)
    with open(CSV_DETALHADO, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["requisicoes_simultaneas", "repeticao", "tempo_medio_ms"])
        writer.writerows(resultados_detalhados)

    # Salvar CSV RESUMO (média final por carga) - opcional, mas útil
    with open(CSV_RESUMO, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["requisicoes_simultaneas", "tempo_medio_ms"])
        writer.writerows(resultados_resumo)

    print("\n" + "=" * 55)
    print(f"  Resultados detalhados salvos em: {CSV_DETALHADO}")
    print(f"  Resultados resumo salvos em:     {CSV_RESUMO}")
    print("=" * 55)


if __name__ == "__main__":
    main()