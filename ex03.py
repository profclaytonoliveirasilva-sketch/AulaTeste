import pandas as pd

df = pd.read_csv('ClassicDisco.csv')

#exibir todas as linhas de arquivos
#pd.set_option('display.max_rows', None)
#print(df.to_string())

#exibir as 5 primeiras linhas
#print(df.head())
#print(df.tail())

#Ler apenas uma coluna específica (ex: nomes das músicas)
#print(df['Track'])
#Ler apenas uma coluna específica (ex: nomes dos artistas)
#print(df['Artist'])

#filtro = df[df['Year'] > 1980]
#print(filtro)


print(df.shape)

