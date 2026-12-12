import json
import pandas as pd

ARQUIVO_CSV = "transacoes.csv"
ARQUIVO_JSON = "relatorio.json"
METRICAS = [
    "quantidade",
    "total_credito",
    "total_debito",
    "saldo",
    "media",
    "maior_valor",
    "menor_valor",
]


def carregar_validas(caminho_csv):
    """Lê o CSV com pandas e mantém só as linhas válidas."""
    df = pd.read_csv(caminho_csv)

    # Valores que não podem ser convertidos viram NaN (ou NaT, no caso da data)
    df["id"] = pd.to_numeric(df["id"], errors="coerce")
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    df["data"] = pd.to_datetime(df["data"], format="%Y-%m-%d", errors="coerce")

    filtro = (
        df["id"].notna()
        & df["cliente_id"].notna()
        & df["data"].notna()
        & df["tipo"].isin(["credito", "debito"])
        & (df["valor"] > 0)
    )
    return df[filtro].copy()


def resumir_por_mes(df):
    """Agrupa por mês e calcula as mesmas métricas da solução nativa."""
    df["mes"] = df["data"].dt.strftime("%Y-%m")
    creditos = df[df["tipo"] == "credito"]
    debitos = df[df["tipo"] == "debito"]
    grupos = df.groupby("mes")["valor"]

    resumo = pd.DataFrame({
        "quantidade": grupos.count(),
        "total_credito": creditos.groupby("mes")["valor"].sum(),
        "total_debito": debitos.groupby("mes")["valor"].sum(),
        "media": grupos.mean(),
        "maior_valor": grupos.max(),
        "menor_valor": grupos.min(),
    })
    resumo = resumo.fillna(0)
    resumo["saldo"] = resumo["total_credito"] - resumo["total_debito"]

    return resumo[METRICAS].round(2)


def comparar_com_nativo(resumo, caminho_json):
    """Compara o resumo do pandas com o relatorio.json. Retorna as diferenças."""
    with open(caminho_json, "r", encoding="utf-8") as arquivo:
        nativo = json.load(arquivo)["resumo_mensal"]

    diferencas = []

    if sorted(nativo.keys()) != sorted(resumo.index):
        diferencas.append("Os meses encontrados são diferentes.")
        return diferencas

    for mes in resumo.index:
        for metrica in METRICAS:
            valor_pandas = float(resumo.loc[mes, metrica])
            valor_nativo = nativo[mes][metrica]
            if abs(valor_pandas - valor_nativo) > 0.005:
                diferencas.append(
                    f"{mes} - {metrica}: pandas={valor_pandas} nativo={valor_nativo}"
                )

    return diferencas


def main():
    try:
        df = carregar_validas(ARQUIVO_CSV)
    except FileNotFoundError:
        print(f"Erro: arquivo {ARQUIVO_CSV} não encontrado.")
        return

    resumo = resumir_por_mes(df)

    print("===== RESUMO MENSAL (PANDAS) =====")
    print(f"Linhas válidas: {len(df)}")
    print(resumo.to_string())
    print()

    try:
        diferencas = comparar_com_nativo(resumo, ARQUIVO_JSON)
    except FileNotFoundError:
        print(f"Erro: gere o {ARQUIVO_JSON} antes de comparar.")
        return

    print("===== COMPARAÇÃO COM A SOLUÇÃO NATIVA =====")
    if len(diferencas) == 0:
        print("Todos os valores são iguais.")
    else:
        for diferenca in diferencas:
            print(diferenca)


main()
