"""Testes para leitura e validação de planilhas."""
import sys, os, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import pandas as pd
import pytest
from processadores.leitor import gerar_planilha_mock, ler_planilha, COLUNAS_OBRIGATORIAS


def test_gerar_mock_cria_arquivo(tmp_path):
    caminho = str(tmp_path / "mock.xlsx")
    resultado = gerar_planilha_mock(caminho)
    assert os.path.exists(resultado)

def test_ler_planilha_mock_valida(tmp_path):
    caminho = str(tmp_path / "mock.xlsx")
    gerar_planilha_mock(caminho)
    df = ler_planilha(caminho)
    assert len(df) > 0
    for col in COLUNAS_OBRIGATORIAS:
        assert col in df.columns

def test_ler_planilha_colunas_faltando(tmp_path):
    caminho = str(tmp_path / "incompleto.xlsx")
    pd.DataFrame([{"coluna_errada": 1}]).to_excel(caminho, index=False)
    with pytest.raises(ValueError, match="Colunas obrigatorias ausentes"):
        ler_planilha(caminho)
