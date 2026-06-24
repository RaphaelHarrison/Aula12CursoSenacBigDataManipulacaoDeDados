import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt 


# obtendo os dados
try:
    print('Obtendo os dados...')

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # iso-8859-1  | utf-8  | latin1 | cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')
    
    # delimitando as variáveis
    df_recuperacao_veiculos = df_ocorrencias[['cisp', 'recuperacao_veiculos']]

    # agrupando e quantificando as variáveis quantitativa
    df_recuperacao_veiculos = df_recuperacao_veiculos.groupby('cisp', as_index=False)['recuperacao_veiculos'].sum()

    # ordenando em decrescente:
    df_recuperacao_veiculos = df_recuperacao_veiculos.sort_values(by='recuperacao_veiculos', ascending=False)
    
    # print(df_recuperacao_veiculos)

except Exception as e:
    print(f'Erro ao obter os dados: {e}')
    exit()
    
try: 
    print('Obtendo informações a cerca dos roubos de veículos... ')
    array_recuperacao_veiculos = np.array(df_recuperacao_veiculos['recuperacao_veiculos'])

    media_recuperacao_veiculos = np.mean(array_recuperacao_veiculos)
    mediana_recuperacao_veiculos = np.median(array_recuperacao_veiculos)
    distancia = abs((media_recuperacao_veiculos - mediana_recuperacao_veiculos) / mediana_recuperacao_veiculos * 100)


    print('\nMedidas de tendência Central')
    print(40*'=')
    print(f'Média: {media_recuperacao_veiculos}')
    print(f'Mediana: {mediana_recuperacao_veiculos}')
    print(f'Distância ente média e mediana: {distancia}%')

    # --------------------------------------------------------------------------
    # FUNDAMENTAÇÃO 1: Heterogeneidade e Discrepância dos Dados
    # A distância de 137.29% entre a média (3820.35) e a mediana (1610.0) revela 
    # uma forte assimetria no dataset. A mediana indica que 50% das delegacias 
    # recuperaram até 1.610 veículos. O fato de a média ser mais que o dobro 
    # da mediana prova que o cálculo médio está sendo severamente inflacionado 
    # por um grupo restrito de delegacias com registros extraordinariamente altos.
    # --------------------------------------------------------------------------

    # Obtendo os quartis
    q1 = np.quantile(array_recuperacao_veiculos, 0.25)
    q2 = np.quantile(array_recuperacao_veiculos, 0.50)
    q3 = np.quantile(array_recuperacao_veiculos, 0.75)

    print('\nMedidas de Posição')
    print(40*'=')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')
    
    # --------------------------------------------------------------------------
    # FUNDAMENTAÇÃO 2: Análise dos Quartis
    # - Q1 (284.25): 25% das delegacias (com menor atividade) recuperaram no máximo 284 veículos.
    # - Q3 (5424.75): 75% das delegacias recuperaram até 5.424 veículos. 
    # Isso implica que os 25% restantes do topo concentram volumes gigantescos, 
    # alcançando o teto de 31.846 recuperações.
    # --------------------------------------------------------------------------


    # menores
    df_recuperacao_veiculos_menores = df_recuperacao_veiculos[df_recuperacao_veiculos['recuperacao_veiculos'] < q1]

    # maiores
    df_recuperacao_veiculos_maiores = df_recuperacao_veiculos[df_recuperacao_veiculos['recuperacao_veiculos'] > q3]
    
    print('\nMunicípios com Mais Recuperações')
    print(40*'=')
    print(df_recuperacao_veiculos_maiores)

    print('\nMunicípios com Menos Recuperações')
    print(40*'=')
    # ordem decrescente
    print(df_recuperacao_veiculos_menores.sort_values(by='recuperacao_veiculos', ascending=True))

    
except Exception as e:
    print(f'Erro ao obter padrão médio {e}')
    exit()
    
    
# Medidas de Dispersão - Amplitude Total
try:
    maximo = np.max(array_recuperacao_veiculos)
    minimo = np.min(array_recuperacao_veiculos)
    amplitude = maximo - minimo

    print('\nMedidas de Dispersão')
    print(40*'=')
    print(f'Máximo: {maximo}')
    print(f'Mínimo: {minimo}')
    print(f'Amplitude Total: {amplitude}')
    
    # --------------------------------------------------------------------------
    # FUNDAMENTAÇÃO 3: Amplitude Total
    # A amplitude de 31.828 unidades é massiva (praticamente o valor máximo). 
    # Ela reitera a gigantesca disparidade do cenário de segurança e atuação 
    # entre a CISP com menor registro (18 veículos) e a de maior registro (31.846).
    # --------------------------------------------------------------------------

except Exception as e:
    print(f'Erro ao calcular medida de dispersão {e}')
    
    
# Outliers
try:
    iqr = q3 - q1

    # limite inferior
    limite_inferior = q1 - (1.5 * iqr)

    # limite superior
    limite_superior = q3 + (1.5 * iqr)


    # outliers
    df_recuperacao_veiculos_outliers_superiores = df_recuperacao_veiculos[df_recuperacao_veiculos['recuperacao_veiculos'] > limite_superior]
        
    df_recuperacao_veiculos_outliers_inferiores = df_recuperacao_veiculos[df_recuperacao_veiculos['recuperacao_veiculos'] < limite_inferior]

    print('\nMedidas:')
    print(40*'=')
    print(f'Mínimo: {minimo}')
    print(f'Limite Inferior: {limite_inferior}')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')  # mediana
    print(f'Q3: {q3}')
    print(f'IQR: {iqr}')
    print(f'Limite Superior: {limite_superior}')
    print(f'Máximo: {maximo}')


    # --------------------------------------------------------------------------
    # FUNDAMENTAÇÃO 4: Identificação de Outliers
    # O corte superior estatístico foi definido em 13.135,5 veículos. O algoritmo 
    # detectou exatamente 9 delegacias (CISPs 59, 39, 21, 64, 34, 72, 54, 38 e 27) 
    # operando além desse limite. Elas representam anomalias estatísticas positivas, 
    # causadas muito provavelmente por fatores geográficos (ex: Baixada Fluminense/Zonas Críticas) 
    # ou grande densidade populacional e de frotas circulantes.
    # --------------------------------------------------------------------------
    
    print('\nOutliers Superiores:')
    print(40*'=')
    if len(df_recuperacao_veiculos_outliers_superiores) == 0:
        print('Não existe outliers superiores')
    else:
        print(df_recuperacao_veiculos_outliers_superiores)


    print('\nOutliers Inferiores:')
    print(40*'=')
    if len(df_recuperacao_veiculos_outliers_inferiores) == 0:
        print('Não existe outliers inferiores')
    else:
        print(df_recuperacao_veiculos_outliers_inferiores)

except Exception as e:
    print(f'Erro ao calcular Outliers {e}')
    
# Calculando a Assimetria
try:
    assimetria = df_recuperacao_veiculos['recuperacao_veiculos'].skew()

    curtose = df_recuperacao_veiculos['recuperacao_veiculos'].kurtosis()

    print('\nMedidas de Distribuição')
    print(40*'=')
    print(f'Assimetria: {assimetria}')
    print(f'Curtose: {curtose}')

# --------------------------------------------------------------------------
    # FUNDAMENTAÇÃO 5: Geometria da Distribuição
    # - Assimetria (2.62 > 1): Classificada como Positiva Alta. Confirma visualmente 
    #   uma cauda alongada à direita do gráfico. A maioria das delegacias registra 
    #   poucas recuperações, enquanto poucas empurram a cauda para o infinito positivo.
    # - Curtose (8.09 > 0): Classificada como Leptocúrtica. Indica um pico muito 
    #   pronunciado (alta concentração de dados na faixa inicial de valores baixos) 
    #   associado a caudas pesadas repletas de outliers severos.
    # --------------------------------------------------------------------------

except Exception as e:
    print(f'Erro ao calcular medida de distribuição: {e}')
    

# Medidas de Dispersão "Variabilidade"
try:
    print("Calculado a Variabilidade dos Dados")
    
    variancia = np.var(array_recuperacao_veiculos)
    
    distancia_var_media = variancia / (media_recuperacao_veiculos ** 2) * 100
    
    desvio_padrao = np.std(array_recuperacao_veiculos)
    
    coef_variacao = desvio_padrao / media_recuperacao_veiculos
    
    
    print("\nMedidas de dispersão")
    print(40*"=")
    print(f"Variância: {variancia}")    
    print(f"A diferença entre Média e Variância: {distancia_var_media} %")    
    print(f"Desvio Padrão: {desvio_padrao}")    
    print(f"Coeficiente de Variação: {coef_variacao}")    
    
    # --------------------------------------------------------------------------
    # FUNDAMENTAÇÃO 6: Variabilidade Real
    # O Coeficiente de Variação (CV) de 1.49 (ou 148.92%) destrói qualquer premissa 
    # de homogeneidade. Estatisticamente, um CV > 0.30 (30%) já indica dados 
    # heterogêneos. Estar em quase 150% comprova um desvio padrão (5689.41) maior 
    # que a própria média (3820.35), indicando um cenário de extrema desigualdade operacional.
    # --------------------------------------------------------------------------


except Exception as e:
    print(f"Erro ao calcular a disprsão {e}")
    
    
# Visualizando os dados
try:
    # Cria uma matriz de 3 linhas e 2 colunas (6 espaços no total)
    plt.subplots(3, 2, figsize=(16, 12))

    # POSIÇÃO 1: Delegacias com Maiores Casos
    plt.subplot(3, 2, 1)
    df_recuperacao_veiculos_maiores_grafico = (
        df_recuperacao_veiculos_maiores
        .sort_values(by='recuperacao_veiculos', ascending=False)
        .head(10)
        .sort_values(by='recuperacao_veiculos')
    )
    plt.barh(
        df_recuperacao_veiculos_maiores_grafico['cisp'].astype(str), 
        df_recuperacao_veiculos_maiores_grafico['recuperacao_veiculos'], 
        color='royalblue'
    )
    for i, valor in enumerate(df_recuperacao_veiculos_maiores_grafico["recuperacao_veiculos"]):
        plt.text(valor + 300, i, f"{valor:,}", ha="left", va="center", fontsize=8)
    plt.title('Delegacias com maiores casos de recuperação')
    plt.xlabel("Recuperações")

    # POSIÇÃO 2: Delegacias com Menores Casos
    plt.subplot(3, 2, 2) 
    df_recuperacao_veiculos_menores_grafico = ( 
        df_recuperacao_veiculos_menores
        .sort_values(by='recuperacao_veiculos', ascending=False)
        .head(10)
        .sort_values(by='recuperacao_veiculos')
    )
    plt.barh(
        df_recuperacao_veiculos_menores_grafico["cisp"].astype(str), 
        df_recuperacao_veiculos_menores_grafico["recuperacao_veiculos"], 
        color='indianred'
    )
    for i, valor in enumerate(df_recuperacao_veiculos_menores_grafico["recuperacao_veiculos"]):
        plt.text(valor + 5, i, f"{valor:,}", ha="left", va="center", fontsize=8)
    plt.title('Delegacias com menores casos de recuperação')
    plt.xlabel("Recuperações")

    # POSIÇÃO 3: Boxplot
    plt.subplot(3, 2, 3)
    plt.boxplot(array_recuperacao_veiculos, vert=False, showmeans=True)
    plt.title('Distribuição das Recuperações (Boxplot)')
    plt.xlabel("Quantidade Recuperada")

    # POSIÇÃO 4: Histograma
    plt.subplot(3, 2, 4)
    plt.hist(array_recuperacao_veiculos, bins=20, edgecolor='black', alpha=0.7)
    plt.axvline(media_recuperacao_veiculos, color='red', linestyle='--', linewidth=1.5, label=f'Média ({media_recuperacao_veiculos:.0f})')
    plt.axvline(mediana_recuperacao_veiculos, color='green', linestyle='-', linewidth=1.5, label=f'Mediana ({mediana_recuperacao_veiculos:.0f})')
    plt.title('Frequência de Recuperações (Histograma)')
    plt.xlabel("Quantidade Recuperada")
    plt.ylabel("Frequência (Número de CISPs)")
    plt.legend()

    # POSIÇÃO 5: Resumo Estatístico - Medidas de Posição
    plt.subplot(3, 2, 5) 
    plt.text(0.1, 0.85, f'Média: {media_recuperacao_veiculos:.2f}', fontsize=11)
    plt.text(0.1, 0.70, f'Mediana: {mediana_recuperacao_veiculos:.2f}', fontsize=11)
    plt.text(0.1, 0.55, f'Distância Média/Mediana: {distancia:.2f}%', fontsize=11)
    plt.text(0.1, 0.40, f'Menor Valor: {minimo}', fontsize=11)
    plt.text(0.1, 0.25, f'Maior Valor: {maximo}', fontsize=11)
    plt.text(0.1, 0.10, f'Amplitude Total: {amplitude}', fontsize=11)
    
    plt.text(0.55, 0.85, f'Q1: {q1:.2f}', fontsize=11)
    plt.text(0.55, 0.70, f'Q3: {q3:.2f}', fontsize=11)
    plt.text(0.55, 0.55, f'Limite Inferior: {limite_inferior:.2f}', fontsize=11)
    plt.text(0.55, 0.40, f'Limite Superior: {limite_superior:.2f}', fontsize=11)
    plt.title('Resumo Estatístico - Tendência Central e Quartis', fontsize=12, fontweight='bold')
    plt.axis('off')

    # POSIÇÃO 6: Resumo Estatístico - Distribuição e Variabilidade
    plt.subplot(3, 2, 6)
    plt.text(0.1, 0.85, f"Assimetria: {assimetria:.2f}", fontsize=11)
    plt.text(0.1, 0.70, f"Curtose: {curtose:.2f}", fontsize=11)
    plt.text(0.1, 0.55, f"Desvio Padrão: {desvio_padrao:.2f}", fontsize=11)
    plt.text(0.1, 0.40, f"Coeficiente de Variação: {coef_variacao:.2f}", fontsize=11)
    plt.text(0.1, 0.25, f"Variância: {variancia:.2f}", fontsize=11)
    plt.text(0.1, 0.10, f"Distância Var/Média: {distancia_var_media:.2f}%", fontsize=11)
    plt.title('Resumo Estatístico - Dispersão e Forma', fontsize=12, fontweight='bold')
    plt.axis('off')

    plt.tight_layout()
    plt.show()

except Exception as e:
    print(f'Erro ao plotar gráfico: {e}')
    
    
# Respostas
# 1º Não, os dados apresentam forte heterogeneidade entre as delegacias pois a MEDIA é 137,29% superior a MEDIANA indicando que poucas delegacias possuem números extremamente elevados e puxam a média para cima.

# 2º Sim, o IQR identificou 9 delegacias como outliers superiores

# 3º As delegacias com maior número de recuperação são: 59, 39, 21, 64, 34. As delegacias com menor número de recuperação são: 45, 92, 138, 156, 11

# 4º Os números mostram desigualdade operacional, forte concentração de recuperações em algumas delegacias o que também pode indicar concentração geográfica