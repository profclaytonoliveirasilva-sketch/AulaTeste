import pandas as pd

df = pd.read_excel('bancos.xlsx')

#print(df[df['Banco']  == 'Banco do Brasil'][['Banco', 'Descrição']])


#filtro = df[df['Banco'] == 'Banco do Brasil']


#print(filtro)
#print(df)

#print(df.columns)


# 2. Adicionar uma nova coluna chamada 'Nova_Coluna'
df['Exemplo5'] = None  # ou df['Nova_Coluna'] = [10, 20, 30, ...]

# 3. Salvar o resultado de volta no Excel
df.to_excel('bancos.xlsx', index=False)

print("Coluna adicionada com sucesso!")

print(df)
