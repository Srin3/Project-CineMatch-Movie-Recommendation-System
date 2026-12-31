import pandas as pd

df=pd.read_csv(r'Data/recommends_movies.csv')

df= df.drop(['Unnamed: 0'],axis=1, errors='ignore')

