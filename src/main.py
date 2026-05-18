import pandas as pd
import matplotlib.pyplot as plt

# Importa as funções analíticas de cada arquivo de pergunta
from pergunta1 import analisar_p1
from pergunta2 import analisar_p2
from pergunta3 import analisar_p3

def executar_diagnostico_e_etl(caminho_raw):
    """
    Realiza a ingestão da base bruta, executa um diagnóstico de 
    qualidade de dados (printado no terminal) e aplica as regras de ETL.
    """
    print("=" * 60)
    print("      ANÁLISE INICIAL DA BASE DE DADOS BRUTA (RAW)      ")
    print("=" * 60)
    
    print("\nAnálise de colunas e linhas")
    df = pd.read_csv(caminho_raw)

    print(f"-> Tamanho da base: {df.shape[0]} linhas e {df.shape[1]} colunas.\n")
    
    print(f"-> Colunas da base: {df.columns.to_list()} \n")

    print("-> Primeiras linhas:")
    print(df.head())

    print(f"\n -> Tipos usados nas colunas: \n {df.dtypes} \n")

    print(f"-> Descrição da base: \n {df.describe()} \n")
    print("-" * 50)

    print("\n-Análise de valores ausentes/nulos")
    nulos = df.isnull().sum()
    porcentagem_nulos = (df.isnull().sum() / len(df)) * 100
    df_nulos = pd.DataFrame({'Total Nulos': nulos, 'Percentual (%)': porcentagem_nulos})
    print(df_nulos[df_nulos['Total Nulos'] > 0] if nulos.sum() > 0 else "-> Nenhum valor nulo encontrado na base bruta.\n")
    print("-" * 50)
    
    print("\nAnálise de linhas duplicatas")
    total_duplicadas = df.duplicated().sum()
    print(f"-> Linhas duplicadas encontradas: {total_duplicadas} \n")
    print("-" * 50)
    
    print("\nAuditoria de tipagem de colunas")
    print(f"{'Coluna'} | {'Tipo Inferido'} | {'Status Esperado'}")
    print("-" * 65)
    
    # o tipo se espera nas colunas deste dataset (tipos inferidos vs. esperados)
    expectativas = {
        'age': 'Numérico (Int)',
        'gender': 'Categórico (String/Object)',
        'daily_social_media_hours': 'Numérico (Float)',
        'academic_performance': 'Numérico (Float - GPA)',
        'social_interaction_level': 'Categórico (String/Object)',
        'sleep_hours': 'Numérico (Float)',
        'screen_time_before_sleep': 'Numérico (Float)',
        'stress_level': 'Numérico (Int/Escala)',
        'anxiety_level': 'Numérico (Int/Escala)'
    }
    
    for col in df.columns:
        tipo_real = str(df[col].dtype)
        tipo_print = "Numérico" if "int" in tipo_real or "float" in tipo_real else "Categórico/Texto"
        esperado = expectativas.get(col, "Não mapeado")
        print(f"{col} | {tipo_print} | {esperado}")
        
    print("=" * 60)
    print("            INICIANDO TRATAMENTO E ETL             ")
    print("=" * 60)
    
    # --- PROCESSAMENTO (ETL) ---
    
    # Tratamento de duplicatas
    if total_duplicadas > 0:
        df = df.drop_duplicates()
        print("\n-> Duplicatas removidas da memória.\n")
    else:
        print("\n-> Nenhum dado duplicado foi encontrado.\n")
    
    # Remoção de colunas não utilizadas neste projeto
    colunas_para_manter = [
        'age', 'daily_social_media_hours', 'academic_performance', 
        'social_interaction_level', 'stress_level', 'anxiety_level'
    ]
    df = df[colunas_para_manter].copy()
    print("-> Colunas desnecessárias removidas. Mantidas apenas as variáveis do escopo deste projeto.\n")

    # Tratamento de nulos
    if df.isnull().sum().sum() > 0:
        for col in df.columns:
            if df[col].dtype in ['int64', 'float64']:
                df[col] = df[col].fillna(df[col].median())
            else:
                df[col] = df[col].fillna(df[col].mode()[0])
        print("\n-> Valores nulos devidamente tratados/imputados.\n")
    else:
        print("-> Nenhum dado nulo foi encontrado.\n")
        
    # Criação de nova coluna para ser usada na pergunta 2
    df['mental_overload_score'] = df['stress_level'] + df['anxiety_level']
    print("-> Nova coluna 'mental_overload_score' gerada com sucesso.\n")
    
    print("\n---  ETL Concluído - dados limpos e prontos para as análises das perguntas.  ---\n")
    
    return df

if __name__ == "__main__":
    CAMINHO_RAW = "data/raw/Teen_Mental_Health_Dataset.csv"
    CAMINHO_PROCESSED = "data/processed/Dataset_Final_Processed.csv"
    
    df_limpo = executar_diagnostico_e_etl(CAMINHO_RAW)
    df_limpo.to_csv(CAMINHO_PROCESSED, index=False)
    print(f"Sucesso: arquivo limpo gerado em: {CAMINHO_PROCESSED}\n")
    
    analisar_p1(df_limpo)
    analisar_p2(df_limpo)
    analisar_p3(df_limpo)
    
    print("Exibindo todas as visualizações simultaneamente...")
    plt.show()