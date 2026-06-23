import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt 


# obtendo os dados
try:
    print('Obtendo os dados...')

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # iso-8859-1  | utf-8  | latin1 | cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')
    
    # Filtrando por ANO
    # df_ocorrencias  = df_ocorrencias[
    #     (df_ocorrencias["ano"] == 2022) |
    #     (df_ocorrencias["ano"] == 2023)
    # ]
    
    # Filtrando por ANO(método IsIn([]))
    # df_ocorrencias = df_ocorrencias[df_ocorrencias["ano"].isin([2020,2021,2023,2024,2025])]
    
    # Filtrando por região = Baixada Fluminense
    # df_roubo_veiculo = df_ocorrencias[df_ocorrencias["regiao"] == "Baixada Fluminense"]
    
    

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


    # Obtendo os quartis
    q1 = np.quantile(array_recuperacao_veiculos, 0.25)
    q2 = np.quantile(array_recuperacao_veiculos, 0.50)
    q3 = np.quantile(array_recuperacao_veiculos, 0.75)

    print('\nMedidas de Posição')
    print(40*'=')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')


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
    # Amplitude Total = maior_valor - menor_valor
    # Quanto mais próximo de zero, maior a homogeneidade dos dados
    # Se for igual a 0, todos os dados são iguais
    # Quanto mais próximo do maior valor, maior a dispersão
    maximo = np.max(array_recuperacao_veiculos)
    minimo = np.min(array_recuperacao_veiculos)
    amplitude = maximo - minimo

    print('\nMedidas de Dispersão')
    print(40*'=')
    print(f'Máximo: {maximo}')
    print(f'Mínimo: {minimo}')
    print(f'Amplitude Total: {amplitude}')

except Exception as e:
    print(f'Erro ao calcular medida de dispersão {e}')
    
    
# Outliers
try:
#   IQR (Intervalo Interquartil)
#   É a amplitude dos 50% dos dados mais centrais
#   IQR = q3 - q1
#   Ele ignora os valores mais extremos, max e min estão fora.
#   Não sofre influência dos extremos
#   Quanto mais próximo de zero, maior a homogeneidade dos dados
#   Se for igual a 0, todos os dados são iguais
#   Quanto mais próximo do Q3, maior a dispersão
    iqr = q3 - q1  # 969.5

    # print(f'\nIQR: {iqr}')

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
    # Assimetria
    # Medida q indica como os dados estão distriuidos em torno do valor central
    # Estão distribuidos em torno do Centro?
    # Existe uma qtd maior de registros altos ou baixos?
    # Para que lado está o peso.
    # É a medida usada para descrever o grau de simetria ou assimetria

    # INTERPRETAÇÃO (Pontos de Observação):
    # Assimetria > 1: Positiva Alta
    # Valores Altos puxando a média para cima.
    # A média tende a ser maior que a mediana

    # Assimetria entre 0.5 e 1: Positiva Moderada
    # Há cauda à direita, mas é menos acentuada

    # Assimetria entre -0.5 e 0.5: Distribuição aproximadamente Simétrica
    # Tendência de dados equilibrados
    # A média, a mediana, e a moda tenha valores próximos

    # Assimetria entre -1 e -0.5: Negativa Moderada
    # Há cauda à esquerda, mas é menos acentuada

    # Assimetria < -1: Negativa Alta
    # Valores Baixo puxando a média para Baixo.
    # A média tende a ser menor que a mediana
    assimetria = df_recuperacao_veiculos['recuperacao_veiculos'].skew()


    # Curtose de Fisher (Padrão do Pandas)
    # Descreve o formato da distribuição
    # Nos ajuda a entender como os dados estão concentrados, 
    # se próximo a média, ou mais espalhados.
    # Pode indicar outliers.

    # Interpretação:
    # Curtose = 0 (Mesocúrtica)
    # Concentração moderada no centro
    # Extremos com menos relevância


    # Curtose > 0 (leptocúrtica) 
    # Pico mais alto
    # Mais valores próximo a média
    # Comum ter outliers bem pesados


    # Curtose < 0 (platicúrtica)
    # Pico mais achatado
    # Dados mais espalhado
    # Poucos extremos, mas pode haver outliers

    curtose = df_recuperacao_veiculos['recuperacao_veiculos'].kurtosis()

    print('\nMedidas de Distribuição')
    print(40*'=')
    print(f'Assimetria: {assimetria}')
    print(f'Curtose: {curtose}')

except Exception as e:
    print(f'Erro ao calcular medida de distribuição: {e}')
    

# Medidas de Dispersão "Variabilidade"
try:
    print("Calculado a Variabilidade dos Dados")
    # Variância
    # É uma medida para observar a dispersão dos dados
    # Observa-se em relação a média
    # É a média dos quadrados, das diferenças entre cada valor e a média
    # OBS: O resultado da Variância está elevado ao quadrado
    
    # Interpretação:
    # Quanto maior a variância, maior é o afastamento dos valores em relação a média
    # Nesse caso, a variância elevada indica alta dispersão
    
    variancia = np.var(array_recuperacao_veiculos)
    
    distancia_var_media = variancia / (media_recuperacao_veiculos ** 2) * 100
    
    # Desvio Padrão
    # É a raiz quadrada da variância
    # É a normalização da Variância. Por isso é mais facil a interpretação
    # Apresentar o quanto os dados estão afatstados da média, tanto para mais, quanto para menos 
    desvio_padrao = np.std(array_recuperacao_veiculos)
    
    
    # Coeficiente de Variação
    # É a magnitude do Desvio Padrão em relação a média
    coef_variacao = desvio_padrao / media_recuperacao_veiculos
    
    
    print("\nMedidas de dispersão")
    print(40*"=")
    print(f"Variância: {variancia}")    
    print(f"A diferença entre Média e Variância: {distancia_var_media} %")    
    print(f"Desvio Padrão: {desvio_padrao}")    
    print(f"Coeficiente de Variação: {coef_variacao}")    
    
    


except Exception as e:
    print(f"Erro ao calcular a disprsão {e}")
    
    
# Visualizando os dados
try:
    # mostrando cidade com maiores roubos
    # plt.figure(figsize=(16, 8))
    plt.subplots(2, 2, figsize=(16, 8))


    # 1 Maiores
    plt.subplot(2, 2, 1)
    
    df_recuperacao_veiculos_maiores = (
        df_recuperacao_veiculos_maiores
        .sort_values(by='recuperacao_veiculos', ascending=False)
        .head(10)
        .sort_values(by='recuperacao_veiculos')
    )
    plt.barh(
        df_recuperacao_veiculos_maiores['cisp'].astype(str), # A função "astype(str) faz o gráfico mostrar o número dentro da barra"
        df_recuperacao_veiculos_maiores['recuperacao_veiculos'])
    
    # Rótulos de Dados
    # deslocamento = max(df_recuperacao_veiculos_maiores["recuperacao_veiculos"]) * 0.01
    
    for i, valor in enumerate(df_recuperacao_veiculos_maiores["recuperacao_veiculos"]):
        plt.text(
            valor + 300, # posição x
            i, # posição y
            f"{valor:,}",
            ha="center",
            fontsize = 8
        )

    plt.title('Cidades com maiores casos de recuperação')
    plt.xlabel("Recuperações")


    # POSIÇÃO 2 Menores
    plt.subplot(2, 2, 2) 

    df_recuperacao_veiculos_menores = ( 
        df_recuperacao_veiculos_menores
        .sort_values(by='recuperacao_veiculos', ascending=False)
        .head(10)
        .sort_values(by='recuperacao_veiculos')
    )
    
    plt.barh(
        df_recuperacao_veiculos_menores["cisp"].astype(str),
        df_recuperacao_veiculos_menores["recuperacao_veiculos"])

    for i, valor in enumerate(df_recuperacao_veiculos_menores["recuperacao_veiculos"]):
        plt.text(
            valor + 5, # posição x
            i, # posição y
            f"{valor:,}",
            ha="center",
            fontsize = 8
        )

    plt.title('Cidades com menores casos de recuperação')
    plt.xlabel("Recuperações")


    # POSIÇÃO 3 - BOXPLOT
    plt.subplot(2, 2, 3)
    
    # showfliers=False - retira outliers
    plt.boxplot(array_recuperacao_veiculos, 
                vert=False, 
                showmeans=True)
    
    plt.title('Distribuição das Recuperações')
    plt.xlabel("Quantidade Recuperada")

    # POSIÇÃO 4 - MEDIDAS ESTATÍSTICAS
    plt.subplot(2, 2, 4) 
    plt.text(0.1, 0.9, f'Média: {media_recuperacao_veiculos}', fontsize=10)
    plt.text(0.1, 0.8, f'Mediana: {mediana_recuperacao_veiculos}', fontsize=10)
    plt.text(0.1, 0.7, f'Distância: {distancia}', fontsize=10)
    plt.text(0.1, 0.6, f'Menor Valor: {minimo}', fontsize=10)
    plt.text(0.1, 0.5, f'Limite Inferior: {limite_inferior}', fontsize=10)
    plt.text(0.1, 0.4, f'Q1: {q1}', fontsize=10)
    plt.text(0.1, 0.3, f'Q3: {q3}', fontsize=10)
    plt.text(0.1, 0.2, f'Limite Superior: {limite_superior}', fontsize=10)
    plt.text(0.1, 0.1, f'Maior Valor: {maximo}', fontsize=10)
    plt.text(0.1, 0.0, f'Amplitude Total: {amplitude}', fontsize=10)

    plt.text(0.5,0.9, f"Assimetria: {assimetria}", fontsize=10)
    plt.text(0.5,0.8, f"Curtose: {assimetria}", fontsize=10)
    plt.text(0.5,0.7, f"Variância: {assimetria}", fontsize=10)
    plt.text(0.5,0.6, f"Distância Variância: {distancia_var_media}%", fontsize=10)
    plt.text(0.5,0.5, f"Desvio Padrão: {desvio_padrao}", fontsize=10)
    plt.text(0.5,0.4, f"Coeficiente de Variação: {coef_variacao}", fontsize=10)


    plt.title('Resumo Estatístico')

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