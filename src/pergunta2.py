import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from utils import configurar_grafico

def analisar_p2(df):
    print("\n--- ANÁLISE PERGUNTA 2 (Desempenho Acadêmico vs Redes Sociais) ---")
    
    df_p2 = df.copy()
    
    labels_gpa = ['Desempenho Baixo (< 2.5)', 'Desempenho Médio (2.5 a 3.5)', 'Desempenho Alto (> 3.5)']
    df_p2['faixa_academica'] = pd.cut(
        df_p2['academic_performance'],
        bins=[-np.inf, 2.5, 3.5, np.inf],
        labels=labels_gpa
    )
    
    # agrupa para pegar o tempo de tela
    gpa_agrupado = df_p2.groupby('faixa_academica', observed=False)['daily_social_media_hours'].mean()
    
    print("\nMédia de uso de redes sociais por desempenho acadêmico:")
    print(gpa_agrupado.round(2))
    
    plt.figure(figsize=(8, 5))
    
    cores = ['#ff7675', '#ffeaa7', '#55efc4'] 
    barras = plt.bar(
        gpa_agrupado.index,
        gpa_agrupado.values,
        color=cores,
        edgecolor="#FAFAFA",
        width=0.5
    )
    
    for barra in barras:
        height = barra.get_height()
        plt.text(
            barra.get_x() + barra.get_width()/2., 
            height + 0.1, 
            f'{height:.2f}h', 
            ha='center', va='bottom', fontweight='bold',
            fontsize=10, color='#111827'
        )
        
    configurar_grafico(
        titulo="Pergunta 2: Consumo Médio de Redes Sociais por Desempenho Acadêmico",
        xlabel="Grupos Acadêmicos",
        ylabel="Média de Horas Diárias"
    )
    
    # para não cortar o texto no eixo y
    plt.ylim(0, df_p2['daily_social_media_hours'].max() + 0.5)