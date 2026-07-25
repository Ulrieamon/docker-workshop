import sys
import pandas as pd

print ('hello, c est le premier pipeline d Haimond')

print ('arguments', sys.argv)
month= int(sys.argv[1]);
df=pd.DataFrame({'Noms':['Alice', 'Eric'], 'Numeros':[23, 56]})

df['mois']=month
print(df.head())
df.to_parquet(f"output.{month}.parquet")

print(f'hello nous somme dans le mois={month}')