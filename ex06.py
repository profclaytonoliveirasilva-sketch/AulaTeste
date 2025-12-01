import pandas as pd

df = pd.read_csv('Farmacia.csv',encoding='ISO-8859-1',sep=';')
filtro = df[df['UF'] == 'SP']
print(filtro)
