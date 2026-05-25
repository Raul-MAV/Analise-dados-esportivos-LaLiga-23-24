import pandas as pd
import openpyxl
from openpyxl.chart import BarChart, Reference, Series
from openpyxl.chart.label import DataLabelList

def generate_excel(df_export, media_pos, nome_planilha):
    print(f"📊 A gerar ficheiro Excel nativo ({nome_planilha})...")
    with pd.ExcelWriter(nome_planilha, engine='openpyxl') as writer:
        df_export.to_excel(writer, index=False, sheet_name='Dados_Ofensivos')
        media_pos.to_excel(writer, index=False, sheet_name='Resumo_Posicao')

    wb = openpyxl.load_workbook(nome_planilha)
    ws_dados = wb['Dados_Ofensivos']
    ws_resumo = wb['Resumo_Posicao']

    for row in range(2, ws_dados.max_row + 1):
        ws_dados[f'F{row}'] = f'=D{row}+E{row}'
        ws_dados[f'G{row}'] = f'=IF(F{row}>=15, "ALTO", IF(F{row}>=5, "MÉDIO", "BAIXO"))'

    # =========================================================================
    # GRÁFICO 1: Top 10 (Abordagem Manual Definitiva)
    # =========================================================================
    chart1 = BarChart()
    chart1.type = "bar"
    chart1.style = 10
    chart1.title = "Top 10 Jogadores (Gols + Assistências)"
    chart1.legend = None 
    chart1.height = 12
    chart1.width = 18

    # Pegamos APENAS nos números e APENAS nos nomes (ignoramos a linha 1 dos títulos)
    valores1 = Reference(ws_dados, min_col=6, min_row=2, max_row=11)
    categorias1 = Reference(ws_dados, min_col=1, min_row=2, max_row=11)
    
    # Criamos a SÉRIE ÚNICA à força e colamos no gráfico
    serie1 = Series(valores1, title="Total Participações")
    chart1.series.append(serie1)
    chart1.set_categories(categorias1)

    # Aplicamos a cor azul à nossa série única
    s1 = chart1.series[0]
    s1.graphicalProperties.solidFill = "2F5597" 
    s1.graphicalProperties.line.noFill = True

    # Rótulos limpos
    s1.dLbls = DataLabelList()
    s1.dLbls.showVal = True       
    s1.dLbls.showCatName = False  
    s1.dLbls.showSerName = False  
    s1.dLbls.position = "outEnd"  

    # Configuração de eixos
    chart1.y_axis.scaling.orientation = "maxMin"
    chart1.x_axis.majorGridlines = None
    chart1.y_axis.majorGridlines = None
    
    ws_dados.add_chart(chart1, "I2")

    # =========================================================================
    # GRÁFICO 2: Média por Posição (Abordagem Manual Definitiva)
    # =========================================================================
    chart2 = BarChart()
    chart2.type = "col"
    chart2.style = 10
    chart2.title = "Média de Gols por Posição"
    chart2.legend = None
    chart2.height = 10
    chart2.width = 18

    valores2 = Reference(ws_resumo, min_col=2, min_row=2, max_row=ws_resumo.max_row)
    categorias2 = Reference(ws_resumo, min_col=1, min_row=2, max_row=ws_resumo.max_row)
    
    serie2 = Series(valores2, title="Média Gols")
    chart2.series.append(serie2)
    chart2.set_categories(categorias2)

    s2 = chart2.series[0]
    s2.graphicalProperties.solidFill = "E67E22"
    s2.graphicalProperties.line.noFill = True

    s2.dLbls = DataLabelList()
    s2.dLbls.showVal = True
    s2.dLbls.showCatName = False
    s2.dLbls.showSerName = False
    s2.dLbls.position = "outEnd"

    chart2.x_axis.majorGridlines = None
    chart2.y_axis.majorGridlines = None
    
    ws_dados.add_chart(chart2, "I24")

    for col in ['A', 'B', 'C']:
        ws_dados.column_dimensions[col].width = 22

    wb.save(nome_planilha)
    print(f"✅ SUCESSO! Ficheiro gerado com gráficos estéticos: '{nome_planilha}'.")