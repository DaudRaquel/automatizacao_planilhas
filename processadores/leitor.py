"""Leitura e validação de planilhas de tarifas."""
from pathlib import Path
import pandas as pd


COLUNAS_OBRIGATORIAS = [
    "estabelecimento", "tipo_transacao", "percentual_taxa",
    "valor_fixo", "data_vigencia_inicio", "data_vigencia_fim"
]


def ler_planilha(caminho: str) -> pd.DataFrame:
    """
    Lê planilha de tarifas (.xlsx ou .csv) e valida estrutura.

    Args:
        caminho: Caminho do arquivo.

    Returns:
        DataFrame validado e com tipos corretos.

    Raises:
        ValueError: Se colunas obrigatórias estiverem faltando.
    """
    ext = Path(caminho).suffix.lower()
    df = pd.read_excel(caminho) if ext in (".xlsx", ".xls") else pd.read_csv(caminho)

    faltando = [c for c in COLUNAS_OBRIGATORIAS if c not in df.columns]
    if faltando:
        raise ValueError(f"Colunas obrigatorias ausentes: {faltando}")

    df["percentual_taxa"]   = pd.to_numeric(df["percentual_taxa"], errors="coerce")
    df["valor_fixo"]        = pd.to_numeric(df["valor_fixo"], errors="coerce")
    df["data_vigencia_inicio"] = pd.to_datetime(df["data_vigencia_inicio"])
    df["data_vigencia_fim"]    = pd.to_datetime(df["data_vigencia_fim"])

    return df


def gerar_planilha_mock(caminho_saida: str = "tarifas_exemplo.xlsx") -> str:
    """Gera planilha de exemplo para testes."""
    dados = {
        "estabelecimento":       ["Loja A", "Loja A", "Loja B", "Loja B", "Loja C"],
        "tipo_transacao":        ["CREDITO", "DEBITO", "CREDITO", "PIX", "CREDITO"],
        "percentual_taxa":       [2.5, 1.2, 2.8, 0.5, 3.0],
        "valor_fixo":            [0.0, 0.0, 0.10, 0.0, 0.15],
        "data_vigencia_inicio":  ["2024-01-01"] * 5,
        "data_vigencia_fim":     ["2024-12-31"] * 5,
    }
    df = pd.DataFrame(dados)
    df.to_excel(caminho_saida, index=False)
    return caminho_saida
