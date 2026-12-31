import numpy as np
from Main.content_based import movies,content_similarity

from Main.collab_based import knn,x_collab

def recommend_movies(title,top_n=10):
    matches=movies[movies['title_name'].str.strip().str.lower()==title.strip().lower()]
    if matches.empty:
        return 'Movie not found'
    idx=matches.index[0]

    ## content-based scores
    content_scores = content_similarity[idx]

    ## collaborative scores
    distances,indices=knn.kneighbors(x_collab[idx].reshape(1,-1),n_neighbors=len(movies))

    collab_scores=np.zeros(len(movies))
    collab_scores[indices[0]]=1-distances[0]

    ## hybrid scores
    final_scores=(0.4 *content_scores + 0.6 * collab_scores)

    final_scores[idx] = -np.inf 
    top_indices =np.argsort(final_scores)[::-1][:max(0, min(top_n, len(movies)-1))]

    result=movies.iloc[top_indices][['title_name','Release_Year']].copy()

    result['similarity_score']=final_scores[top_indices]

    return result.reset_index(drop=True)
