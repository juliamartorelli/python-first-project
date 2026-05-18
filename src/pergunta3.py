import matplotlib.pyplot as plt
from utils import configurar_grafico

def analisar_p3(df):
    print("\n--- ANÁLISE PERGUNTA 3 (Interação Real vs Sobrecarga Mental) ---")
    
    categorias_ordem = ['low', 'medium', 'high']
    dados_agrupados = df.groupby('social_interaction_level')['mental_overload_score'].mean().reindex(categorias_ordem)
    dados_agrupados.index = ['Menor', 'Médio', 'Maior']

    print("\nMédia do score de sobrecarga mental por nível de interação real:")
    print(dados_agrupados.round(2))
    
    plt.figure(figsize=(8, 5))
    
    plt.plot(
        dados_agrupados.index, 
        dados_agrupados.values, 
        marker='o', 
        markersize=10, 
        color='#0984e3', 
        linewidth=3, 
        label='Tendência de Sobrecarga'
    )
    
    plt.grid(True, linestyle='--', alpha=0.5)
    
    for i, valor in enumerate(dados_agrupados.values):
        plt.text(i, valor + 0.1, f"{valor:.2f}", ha='center', va='bottom', fontweight='bold', color='#0984e3')
        
    configurar_grafico(
        titulo="Pergunta 3: Evolução do Score de Sobrecarga Mental por Nível de Interação Real\n(Indicador clínico unificado: ansiedade + estresse)",
        xlabel="Nível de Interação na Vida Real",
        ylabel="Score de Sobrecarga Médio (0 a 20)"
    )
    
    # ajusta o limite do eixo Y com foco na escala do score (0 a 20):
    plt.ylim(dados_agrupados.min() - 1, dados_agrupados.max() + 1)