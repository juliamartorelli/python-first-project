import matplotlib.pyplot as plt
from utils import configurar_grafico

def analisar_p1(df):
    print("\n--- ANÁLISE PERGUNTA 1 (Idade vs Uso de Redes Sociais) ---")
    
    uso_medio_por_idade = df.groupby('age')['daily_social_media_hours'].mean().sort_index()
    print("\nMédia de horas diárias em redes sociais por idade:")
    print(uso_medio_por_idade.round(2))
    
    plt.figure(figsize=(8, 5))
    
    paleta_cores = [
        '#E5E7EB', '#9CA3AF', '#6B7280', '#4B5563', '#374151', '#1F2937', '#111827'
    ]
    valores = uso_medio_por_idade.values
    valores_normalizados = (valores - valores.min()) / (valores.max() - valores.min())
    cores = [paleta_cores[int(v * (len(paleta_cores) - 1))] for v in valores_normalizados]

    uso_medio_por_idade.plot(
        kind='barh', 
        ax=plt.gca(), 
        color=cores, 
        edgecolor='#FAFAFA', 
        width=0.6
    )
    
    configurar_grafico(
        titulo="Pergunta 1: Consumo Médio Diário de Redes Sociais por Idade\n",
        xlabel="Média de Horas Gastas por Dia",
        ylabel="Idade (Anos)"
    )
    
    for i, valor in enumerate(uso_medio_por_idade.values):
        plt.text(valor + 0.1, i, f"{valor:.2f}h", va='center', ha='left', fontweight='bold', fontsize=10)
        
    plt.xlim(0, df['daily_social_media_hours'].max() + 0.5)