import matplotlib.pyplot as plt

def configurar_grafico(titulo, xlabel, ylabel):
    plt.title(titulo, fontsize=14, fontweight='bold', pad=15)
    plt.xlabel(xlabel, fontsize=12)
    plt.ylabel(ylabel, fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()