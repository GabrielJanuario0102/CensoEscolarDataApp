import pandas as pd

dfEscola = pd.read_csv(
                "./microdados_censo_escolar_2025/dados/Tabela_Escola_2025.csv",
                sep=';',
                encoding='latin1',
                low_memory=False
)#dataframe Tabela_Escola

dfMatriculas = pd.read_csv(
                "./microdados_censo_escolar_2025/dados/Tabela_Matricula_2025.csv",
                sep=';',
                encoding='latin1',
                low_memory=False
)#dataframe Tabela Matricula

colunasRequeridasEscola = [
    "NO_ENTIDADE",
    "CO_ENTIDADE",
    "NO_UF",
    "SG_UF",
    "CO_UF",
    "NO_MUNICIPIO",
    "CO_MUNICIPIO",
    "NO_MESORREGIAO",
    "CO_MESORREGIAO",
    "NO_MICRORREGIAO",
    "CO_MICRORREGIAO",
    "NU_ANO_CENSO",
    "NO_REGIAO",
    "CO_REGIAO"
]

colunasRequeridasMatricula = [
    "CO_ENTIDADE",
    "QT_MAT_BAS",
    "QT_MAT_INF",
    "QT_MAT_FUND",
    "QT_MAT_MED",
    "QT_MAT_PROF",
    "QT_MAT_EJA",
    "QT_MAT_ESP"
]

dfMatriculas = dfMatriculas[colunasRequeridasMatricula]

dfEscola = dfEscola[colunasRequeridasEscola]

dfGeral = pd.merge(dfEscola,dfMatriculas,on="CO_ENTIDADE")

dfGeralPB = dfGeral[ dfGeral["SG_UF"]=="PB" ]

dfGeralPBDecrescente = dfGeralPB.sort_values(
    by='QT_MAT_BAS',
    ascending=False
)

dfTop30PB = dfGeralPBDecrescente.head(30)

dfTop30PB.columns = dfTop30PB.columns.str.lower()

dfTop30PB.to_json(
    "escolasPB.json",
    orient='records',
    force_ascii=False,
    indent=4
)


for coluna in dfTop30PB.columns.to_list():
    print(coluna)