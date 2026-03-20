"""
automatizacao_planilhas — Automação de cálculo de tarifas.

Lê planilha de tarifas, aplica sobre transações e gera
relatório Excel formatado com detalhes e resumo por estabelecimento.

Uso:
    python main.py                          # usa dados mock
    python main.py --tarifas tarifas.xlsx  # arquivo real
"""
import argparse
from processadores.leitor     import ler_planilha, gerar_planilha_mock
from processadores.calculador import aplicar_tarifas, resumo_por_estabelecimento
from processadores.exportador import exportar_resultado
import pandas as pd
import numpy as np
import random


def gerar_transacoes_mock(df_tarifas: pd.DataFrame) -> pd.DataFrame:
    """Gera transações fictícias compatíveis com a tabela de tarifas."""
    rows = []
    estabs = df_tarifas["estabelecimento"].unique().tolist()
    tipos  = df_tarifas["tipo_transacao"].unique().tolist()
    for _ in range(500):
        rows.append({
            "estabelecimento": random.choice(estabs),
            "tipo_transacao":  random.choice(tipos),
            "valor":           round(np.random.uniform(20, 3000), 2),
        })
    return pd.DataFrame(rows)


def main(caminho_tarifas: str = None):
    print("\n[1/4] Carregando tabela de tarifas...")
    if caminho_tarifas:
        df_tarifas = ler_planilha(caminho_tarifas)
    else:
        print("      Gerando planilha mock para demonstracao...")
        mock_path  = gerar_planilha_mock()
        df_tarifas = ler_planilha(mock_path)
    print(f"      {len(df_tarifas)} regras de tarifa carregadas.")

    print("[2/4] Gerando transacoes...")
    df_transacoes = gerar_transacoes_mock(df_tarifas)
    print(f"      {len(df_transacoes)} transacoes.")

    print("[3/4] Calculando tarifas...")
    df_detalhado = aplicar_tarifas(df_transacoes, df_tarifas)
    df_resumo    = resumo_por_estabelecimento(df_detalhado)

    print("[4/4] Exportando Excel...")
    caminho = exportar_resultado(df_detalhado, df_resumo)

    total_tarifas = df_detalhado["tarifa"].sum()
    print(f"\n✅  Concluido! Arquivo: {caminho}")
    print(f"    Total tarifas calculadas: R$ {total_tarifas:,.2f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tarifas", type=str, default=None)
    main(caminho_tarifas=ap.parse_args().tarifas)
