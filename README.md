# Impacto das Redes Sociais na Saúde Mental de Adolescentes

Este projeto realiza uma análise exploratória de dados baseada em um dataset público do Kaggle sobre o comportamento de adolescentes nas redes sociais e seus indicadores de saúde mental.

O arquivo main é único ponto de entrada para garantir a reprodutibilidade dos resultados. Uma vez executado, ele realizará:

- Análise de dados inicias: O programa carrega a base bruta da pasta data/raw e realiza um diagnóstico inicial da base de dados bruta que pode ser visuaizada no terminal de execução, que contém análise inicial de valores ausentes/nulos, análise de redundância e tipagem das colunas.
- Ingestão e Diagnóstico: O programa carrega a base bruta da pasta data/raw/ e exibe no terminal o diagnóstico inicial de qualidade (contagem de nulos, tipos de colunas e duplicatas).
- Tratamento e ETL: O script limpa as inconsistências e cria a variável derivada total_screen_time (soma do tempo de redes sociais e tempo de tela antes de dormir).
- Execução das Análises: O DataFrame limpo é repassado para os arquivos pergunta1.py, pergunta2.py e pergunta3.py de forma sequencial. O terminal exibirá as estatísticas e os gráficos do matplotlib abrirão um após o outro na sua tela.
- Carga (Load): Ao fechar as janelas dos gráficos, a base de dados consolidada e limpa é salva automaticamente na pasta data/processed/Teen_Mental_Health_Dataset_Final_Processed.csv.

## Estrutura do Projeto

- `data/`: Contém as pastas `raw/` (dados originais) e `processed/` (base limpa consolidada gerada automaticamente ao fim da execução).
- `src/main.py`: O orquestrador central do projeto. Realiza a ingestão, o diagnóstico de qualidade de dados, a rotina unificada de ETL e aciona as análises sequencialmente.
- `src/utils.py`: Funções utilitárias compartilhadas, responsáveis pela padronização e estilização visual dos gráficos.
- `src/pergunta1.py`, `pergunta2.py`, `pergunta3.py`: Módulos analíticos puros que recebem os dados tratados e geram as estatísticas e gráficos específicos de cada pergunta de pesquisa.

## Como Executar

### 1. Certifique-se de ter o Python 3.10+ instalado.

### 2. Instale as dependências:

```
pip install -r requirements.txt
```

### 3. Para rodar o projeto, execute o script main:

```
python src/main.py
```

## Bibliotecas Utilizadas

- **Pandas:** Para manipulação de DataFrames, tratamento de nulos e agrupamentos.
- **Numpy:** Para suporte a operações matemáticas e estatísticas.
- **Matplotlib:** Para a geração e plotagem dos gráficos estatísticos.
