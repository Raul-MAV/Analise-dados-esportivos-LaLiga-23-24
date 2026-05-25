import pandas as pd

def process_data(caminho_csv):
    print("⚙️ A processar e organizar dados...")
    df = pd.read_csv(caminho_csv, encoding='utf-8', on_bad_lines='skip')
    df.columns = df.columns.str.lower().str.strip()

    col_player = next((c for c in df.columns if c in ['player', 'name', 'jugador', 'nome']), None)
    col_team = next((c for c in df.columns if c in ['squad', 'team', 'equipo', 'clube']), None)
    col_pos = next((c for c in df.columns if c in ['pos', 'position', 'posicion', 'posição']), None)
    col_gls = next((c for c in df.columns if c in ['gls', 'goals', 'goles', 'gols']), None)
    col_ast = next((c for c in df.columns if c in ['ast', 'assists', 'asistencias', 'assistências']), None)

    df_limpo = pd.DataFrame()
    df_limpo['Jogador'] = df[col_player]
    df_limpo['Posicao'] = df[col_pos] if col_pos else 'Desconhecida'
    df_limpo['Clube'] = df[col_team] if col_team else 'Desconhecido'
    df_limpo['Gols'] = pd.to_numeric(df[col_gls], errors='coerce').fillna(0).astype(int)
    df_limpo['Assistencias'] = pd.to_numeric(df[col_ast], errors='coerce').fillna(0).astype(int) if col_ast else 0
    df_limpo = df_limpo.dropna(subset=['Jogador']).drop_duplicates()

    df_limpo['Total_temp'] = df_limpo['Gols'] + df_limpo['Assistencias']
    df_export = df_limpo.sort_values(by='Total_temp', ascending=False).head(10).sort_values(by='Total_temp', ascending=True).drop(columns=['Total_temp'])

    df_export['Total_GA'] = ""
    df_export['Classificacao'] = ""

    media_pos = df_limpo.groupby('Posicao')['Gols'].mean().reset_index().sort_values(by='Gols', ascending=False).head(5)
    media_pos.rename(columns={'Gols': 'Media_Gols'}, inplace=True)
    media_pos['Media_Gols'] = media_pos['Media_Gols'].round(2)

    return df_export, media_pos