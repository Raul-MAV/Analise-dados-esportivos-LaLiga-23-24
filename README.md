# ⚽ Análise de Dados Esportivos: La Liga (ETL Pipeline)

Um pipeline de dados automatizado (ETL) desenvolvido em Python para extrair, transformar e carregar estatísticas ofensivas dos jogadores da La Liga. O sistema processa dados diretos do Kaggle e gera um relatório gerencial em Excel (`.xlsx`), equipado com formatação condicional, fórmulas nativas e gráficos corporativos gerados integralmente via código.

## 🎯 Funcionalidades
* **Extração Automatizada:** Consumo direto do dataset oficial da La Liga via API do Kaggle.
* **Limpeza e Transformação:** Filtragem de dados nulos, padronização de colunas e consolidação de métricas ofensivas (Gols e Assistências).
* **Relatório Dinâmico:** Exportação para Excel nativo com injeção de fórmulas lógicas (ex: classificação de desempenho ALTO/MÉDIO/BAIXO).
* **Data Visualization:** Geração automática de gráficos de barras estéticos (Top 10 Jogadores e Média por Posição) diretamente na planilha, sem qualquer intervenção manual.

## 🛠️ Tecnologias e Bibliotecas

* **[Python 3]: Linguagem principal da aplicação.
* **`pandas`**: Motor de processamento de dados. Responsável pela manipulação de DataFrames, agregação matemática e agrupamento das estatísticas por jogador e posição.
* **`openpyxl`**: Biblioteca fundamental para a engenharia estrutural do relatório. Utilizada para escrever os dados processados, injetar fórmulas Excel diretas nas células (ex: `=D2+E2`) e construir toda a hierarquia visual dos gráficos (eixos, séries e mapeamento de cores).
* **`kagglehub`**: Ferramenta de integração e cache inteligente para download programático do dataset sempre na sua versão mais recente.
* **`python-dotenv`**: Camada de segurança da aplicação. Isola credenciais e chaves de API em variáveis de ambiente, garantindo que o código-fonte permaneça público e seguro.

## 📂 Estrutura do Projeto

```text
Analise-dados-esportivos-LaLiga-23-24/
├── .env                 # (A ser criado localmente) Variáveis de ambiente
├── .gitignore           # Omissão de pastas temporárias, arquivos locais e dados sensíveis
├── data_loader.py       # Script de extração (Integração Kaggle)
├── data_processor.py    # Script de transformação e limpeza (Regras de negócio e Pandas)
├── excel_exporter.py    # Script de carga e visualização (Criação do relatório com Openpyxl)
├── main.py              # Orquestrador central do pipeline ETL
├── requirements.txt     # Dependências e pacotes do projeto
└── README.md            # Documentação técnica central
