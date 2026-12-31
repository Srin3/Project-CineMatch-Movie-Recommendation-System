import pandas as pd
from Main.EDA import df 
from Main.content_based import movies
from scipy.sparse import csr_matrix
from sklearn.decomposition import TruncatedSVD
from sklearn.neighbors import NearestNeighbors 

movie_user=df.pivot_table(index='movie_id',columns='user_id',values='rating',aggfunc='mean').reindex(movies['movie_id']).fillna(0)

sparse_matrix=csr_matrix(movie_user.values)
svd=TruncatedSVD(n_components=50,random_state=3)
x_collab=svd.fit_transform(sparse_matrix)
knn=NearestNeighbors(metric='cosine',algorithm='brute')
knn.fit(x_collab)



