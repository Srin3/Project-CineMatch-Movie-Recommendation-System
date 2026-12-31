import pandas as pd
from Main.EDA import df 
genre_cols=[
    'Action', 'Adventure', 'Animation', "Children's",
    'Comedy', 'Crime', 'Documentary', 'Drama',
    'Fantasy', 'Film-Noir', 'Horror', 'Musical',
    'Mystery', 'Romance', 'Sci-Fi', 'Thriller',
    'War', 'Western'
]

movies=df[['movie_id','title_name','Release_Year']+genre_cols].drop_duplicates(subset='movie_id')
movies=movies.sort_values('movie_id').reset_index(drop=True)

x_content=movies[genre_cols].astype(int)

from sklearn.metrics.pairwise import cosine_similarity 
content_similarity = cosine_similarity(x_content)
