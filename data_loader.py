import os
import kagglehub

def download_and_locate_csv(username, key):
    print("📥 A transferir dados do Kaggle...")
    os.environ['KAGGLE_USERNAME'] = username
    os.environ['KAGGLE_KEY'] = key
    
    try:
        path = kagglehub.dataset_download("sdelquin/laliga-data3")
    except Exception as e:
        raise Exception(f"Erro de Autenticação/Download: {e}")

    caminho_csv = next((os.path.join(r, f) for r, d, files in os.walk(path) for f in files if f.endswith('.csv')), None)
    if not caminho_csv:
        raise FileNotFoundError("Arquivo CSV não encontrado no dataset!")
        
    return caminho_csv