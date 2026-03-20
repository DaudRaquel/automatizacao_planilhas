"""Testes para o módulo de cálculo de tarifas."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import pandas as pd
import pytest
from processadores.calculador import calcular_tarifa, aplicar_tarifas, resumo_por_estabelecimento


def test_calcular_tarifa_so_percentual():
    assert calcular_tarifa(1000.0, 2.5, 0.0) == 25.00

def test_calcular_tarifa_com_fixo():
    assert calcular_tarifa(1000.0, 2.5, 0.10) == 25.10

def test_calcular_tarifa_pix_zero():
    assert calcular_tarifa(500.0, 0.5, 0.0) == 2.50

def test_calcular_tarifa_arredonda_centavos():
    resultado = calcular_tarifa(333.33, 1.5, 0.0)
    assert resultado == round(333.33 * 0.015, 2)

def test_aplicar_tarifas_merge():
    df_transacoes = pd.DataFrame([
        {"estabelecimento": "Loja A", "tipo_transacao": "CREDITO", "valor": 1000.0},
        {"estabelecimento": "Loja A", "tipo_transacao": "DEBITO",  "valor": 500.0},
    ])
    df_tarifas = pd.DataFrame([
        {"estabelecimento": "Loja A", "tipo_transacao": "CREDITO",
         "percentual_taxa": 2.5, "valor_fixo": 0.0},
        {"estabelecimento": "Loja A", "tipo_transacao": "DEBITO",
         "percentual_taxa": 1.2, "valor_fixo": 0.0},
    ])
    resultado = aplicar_tarifas(df_transacoes, df_tarifas)
    assert "tarifa" in resultado.columns
    assert "valor_liquido" in resultado.columns
    assert resultado.loc[0, "tarifa"] == 25.0
    assert resultado.loc[1, "tarifa"] == 6.0

def test_aplicar_tarifas_sem_match_e_zero():
    """Transação sem tarifa cadastrada deve ter tarifa 0."""
    df_t = pd.DataFrame([{"estabelecimento": "Loja X", "tipo_transacao": "PIX", "valor": 200.0}])
    df_tar = pd.DataFrame([{"estabelecimento": "Loja A", "tipo_transacao": "CREDITO",
                             "percentual_taxa": 2.5, "valor_fixo": 0.0}])
    resultado = aplicar_tarifas(df_t, df_tar)
    assert resultado.loc[0, "tarifa"] == 0.0

def test_resumo_por_estabelecimento():
    df = pd.DataFrame([
        {"estabelecimento": "A", "valor": 1000.0, "tarifa": 25.0, "valor_liquido": 975.0},
        {"estabelecimento": "A", "valor": 500.0,  "tarifa": 6.0,  "valor_liquido": 494.0},
        {"estabelecimento": "B", "valor": 200.0,  "tarifa": 1.0,  "valor_liquido": 199.0},
    ])
    resumo = resumo_por_estabelecimento(df)
    a = resumo[resumo["estabelecimento"] == "A"].iloc[0]
    assert a["qtd_transacoes"] == 2
    assert a["volume_bruto"] == 1500.0
    assert a["total_tarifas"] == 31.0
