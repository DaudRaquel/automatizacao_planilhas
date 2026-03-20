# 📋 Automatização de Planilhas de Tarifas

![Tests](https://github.com/DaudRaquel/automatizacao_planilhas/actions/workflows/tests.yml/badge.svg)

Automação do cálculo e geração de planilhas de tarifas financeiras. Lê uma tabela de regras de tarifação, aplica sobre transações e gera relatório Excel formatado com detalhes e resumo por estabelecimento.

## ✨ Funcionalidades

- Leitura e validação automática de planilhas de tarifas (.xlsx / .csv)
- Cálculo de tarifa: `(valor × percentual / 100) + valor_fixo`
- Aplicação via `merge` Pandas — performático para grandes volumes
- Excel de saída com formatação profissional (cabeçalho, moeda, auto-largura)
- Aba de detalhes + aba de resumo por estabelecimento
- Totalmente offline — não precisa de banco de dados

## 🛠️ Stack

`Python` · `Pandas` · `openpyxl` · `NumPy`

## 📁 Estrutura

```
automatizacao_planilhas/
├── main.py
├── processadores/
│   ├── leitor.py       # Leitura e validação de planilhas
│   ├── calculador.py   # Cálculo e aplicação de tarifas
│   └── exportador.py   # Exportação Excel formatado
└── requirements.txt
```

## 🚀 Como rodar

```bash
pip install -r requirements.txt

python main.py                          # demo com dados mock
python main.py --tarifas tarifas.xlsx  # arquivo real
```

---
Desenvolvido por **Raquel Daud** — [LinkedIn](https://www.linkedin.com/in/raquel-daud-72a3991a2/)
