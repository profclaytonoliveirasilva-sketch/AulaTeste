from sqlalchemy import create_engine # type: ignore

import pandas as pd

# Parâmetros de conexão
host = 'localhost'
user = 'root'
password = ''
database = 'aulaPandas'

# Criação da engine de conexão
engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')

# Leitura da tabela
df = pd.read_sql("SELECT * FROM odontologia", con=engine)
print(df)

#df = pd.read_sql("SELECT * FROM odontologia WHERE UF IN ('SP', 'RJ')", con=engine)

#df = pd.read_sql("SELECT distinct UF FROM odontologia", con=engine) 

# Exibição dos dados
#print(df.head())

#print(df.describe())
#print(df.info())
#print(df['titulacao'].head())


#import pandas as pd

df = pd.DataFrame([{
    'nome': 'Maria teste',
    'titulacao': 'pós graduação',
    'registroProfissional': '112-BB',
    'uf': 'RJ',
    'municipio': 'Vassouras'
}])

df.to_sql('odontologia', con=engine, if_exists='append', index=False)

df =pd.read_sql("SELECT * from odontologia WHERE municipio = 'Vassouras'", con=engine) 
print(df)