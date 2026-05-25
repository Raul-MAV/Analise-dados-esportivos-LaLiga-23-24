import os
from dotenv import load_dotenv
from data_loader import download_and_locate_csv
from data_processor import process_data
from excel_exporter import generate_excel

def main():
    print("🚀 Iniciando o pipeline ETL localmente...\n")
    
    load_dotenv()
    
    USERNAME = os.getenv("KAGGLE_USERNAME")
    KEY = os.getenv("KAGGLE_KEY")
    
    if not USERNAME or not KEY:
        print("❌ Erro: Credenciais não encontradas no ficheiro .env")
        return

    pasta_destino = 'result'
    os.makedirs(pasta_destino, exist_ok=True)
    NOME_PLANILHA = os.path.join(pasta_destino, 'laliga_analise_oficial.xlsx')

    try:
        caminho_csv = download_and_locate_csv(USERNAME, KEY)
        df_export, media_pos = process_data(caminho_csv)
        generate_excel(df_export, media_pos, NOME_PLANILHA)
        
    except Exception as e:
        print(f"\n❌ Falha na execução do pipeline: {e}")

if __name__ == "__main__":
    main()