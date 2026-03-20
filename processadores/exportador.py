"""Exportação de planilhas processadas com formatação profissional."""
from pathlib import Path
from datetime import date
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment, numbers
from openpyxl.utils import get_column_letter

OUTPUT_DIR = Path("planilhas_processadas")


def exportar_resultado(df_detalhado: pd.DataFrame,
                       df_resumo: pd.DataFrame) -> str:
    """
    Gera Excel final com aba de detalhes e aba de resumo formatada.

    Returns:
        str: Caminho do arquivo gerado.
    """
    OUTPUT_DIR.mkdir(exist_ok=True)
    hoje = date.today().strftime("%Y%m%d")
    caminho = str(OUTPUT_DIR / f"tarifas_calculadas_{hoje}.xlsx")

    VERDE_ESCURO = "1D6C4E"
    BRANCO       = "FFFFFF"

    with pd.ExcelWriter(caminho, engine="openpyxl") as writer:
        # Aba detalhada
        df_detalhado.to_excel(writer, sheet_name="Detalhes", index=False)
        ws_det = writer.sheets["Detalhes"]
        _formatar_cabecalho(ws_det, VERDE_ESCURO, BRANCO)
        _formatar_moeda(ws_det, colunas_moeda=[3, 5, 6])   # valor, tarifa, liquido
        _auto_largura(ws_det)

        # Aba de resumo
        df_resumo.to_excel(writer, sheet_name="Resumo", index=False)
        ws_res = writer.sheets["Resumo"]
        _formatar_cabecalho(ws_res, VERDE_ESCURO, BRANCO)
        _formatar_moeda(ws_res, colunas_moeda=[2, 3, 4])
        _auto_largura(ws_res)

    return caminho


def _formatar_cabecalho(ws, cor_fundo: str, cor_texto: str):
    for cell in ws[1]:
        cell.font    = Font(bold=True, color=cor_texto)
        cell.fill    = PatternFill("solid", fgColor=cor_fundo)
        cell.alignment = Alignment(horizontal="center")


def _formatar_moeda(ws, colunas_moeda: list[int]):
    fmt = 'R$ #,##0.00'
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            if cell.column in colunas_moeda:
                cell.number_format = fmt


def _auto_largura(ws):
    for col in ws.columns:
        max_w = max(len(str(c.value or "")) for c in col)
        ws.column_dimensions[get_column_letter(col[0].column)].width = max_w + 4
