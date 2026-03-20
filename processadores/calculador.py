"""Cálculo e aplicação de tarifas sobre transações."""
import pandas as pd


def calcular_tarifa(valor_transacao: float,
                    percentual: float,
                    valor_fixo: float) -> float:
    """
    Calcula tarifa sobre uma transação.

    Formula: tarifa = (valor * percentual / 100) + valor_fixo

    Args:
        valor_transacao: Valor bruto da transação.
        percentual:      Taxa percentual (ex: 2.5 para 2,5%).
        valor_fixo:      Valor fixo adicional por transação.

    Returns:
        float: Valor da tarifa calculada.
    """
    return round((valor_transacao * percentual / 100) + valor_fixo, 2)


def aplicar_tarifas(df_transacoes: pd.DataFrame,
                    df_tarifas: pd.DataFrame) -> pd.DataFrame:
    """
    Aplica tabela de tarifas às transações via merge.

    Args:
        df_transacoes: DataFrame com colunas: estabelecimento, tipo_transacao, valor.
        df_tarifas:    DataFrame com a tabela de tarifas.

    Returns:
        DataFrame enriquecido com colunas: tarifa, valor_liquido.
    """
    df = df_transacoes.merge(
        df_tarifas[["estabelecimento", "tipo_transacao", "percentual_taxa", "valor_fixo"]],
        on=["estabelecimento", "tipo_transacao"],
        how="left"
    )

    df["tarifa"] = df.apply(
        lambda r: calcular_tarifa(r["valor"], r["percentual_taxa"], r["valor_fixo"])
        if pd.notna(r["percentual_taxa"]) else 0.0,
        axis=1
    )
    df["valor_liquido"] = (df["valor"] - df["tarifa"]).round(2)

    return df


def resumo_por_estabelecimento(df: pd.DataFrame) -> pd.DataFrame:
    """Consolida totais de tarifa por estabelecimento."""
    return df.groupby("estabelecimento").agg(
        qtd_transacoes=("valor", "count"),
        volume_bruto=("valor", "sum"),
        total_tarifas=("tarifa", "sum"),
        volume_liquido=("valor_liquido", "sum"),
    ).round(2).reset_index()
