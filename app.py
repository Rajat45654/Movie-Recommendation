import os
import streamlit as st
import pickle
import requests
from dotenv import load_dotenv

load_dotenv()
TMDB_API_KEY = os.getenv("TMDB_API_KEY")

def fetch_poster(movie_id):
    url = f'https://api.themoviedb.org/3/movie/{movie_id}?api_key={TMDB_API_KEY}&language=en-US'
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        poster_path = data.get('poster_path')
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"
    except Exception:
        pass
    return "https://via.placeholder.com/500x750?text=No+Poster"

def recommend(movie):
    idx=movies[movies['title']==movie].index[0]
    distances=similarity[idx]
    movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]

    recommended_movies=[]
    recommended_movies_posters=[]
    for m in movies_list:
        movie_id=movies.iloc[m[0]].movie_id
        recommended_movies_posters.append(fetch_poster(movie_id))
        recommended_movies.append(movies.iloc[m[0]].title)
    return recommended_movies,recommended_movies_posters

movies=pickle.load(open('movies.pkl','rb'))
movies_l=movies['title'].values
similarity=pickle.load(open('similarity.pkl','rb'))

st.title('Movie Recommender')

chosen_movie = st.selectbox(
    'Select a movie',
    movies_l
)

if st.button('Recommend'):
    recommended_list,posters=recommend(chosen_movie)
    c1,c2,c3,c4,c5=st.columns(5)
    with c1:
        st.text(recommended_list[0])
        st.image(posters[0])
    with c2:
        st.text(recommended_list[1])
        st.image(posters[1])
    with c3:
        st.text(recommended_list[2])
        st.image(posters[2])
    with c4:
        st.text(recommended_list[3])
        st.image(posters[3])
    with c5:
        st.text(recommended_list[4])
        st.image(posters[4])