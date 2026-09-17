import streamlit as st
import pickle
import pandas as pd
import requests


def fetch_poster(movie_id):
    response=requests.get('https://api.themoviedb.org/3/movie/{}?api_key=dc5160147db46fc42c557da6a12cd986'.format(movie_id))
    data=response.json()
    return 'https://image.tmdb.org/t/p/w500/'+data['poster_path']


def Recommend(movie):
    movie_index=movies[movies['title']==movie].index[0]
    distance=similarities[movie_index]
    movies_list=sorted(list(enumerate(distance)),reverse=True,key=lambda x: x[1])[1:6]


    recommended_movie=[]
    recommended_moviePoster=[]
    for i in movies_list:
        movie_id=movies.iloc[i[0]].movie_id
        recommended_movie.append(movies.iloc[i[0]].title)
        # fetch poster from API
        recommended_moviePoster.append(fetch_poster(movie_id))
    return recommended_movie,recommended_moviePoster


movies_dict=pickle.load(open('movie_dict.pkl','rb'))
movies=pd.DataFrame(movies_dict)
similarities = pickle.load(open('similarities.pkl', 'rb'))


st.title('Movie_recommender system')
selected_movie_name = st.selectbox("Select a movie",(movies['title'].values))


if st.button('Show Recommendation'):
    recommended_movie_names,recommended_movie_posters = Recommend(selected_movie_name)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(recommended_movie_names[0])
        st.image(recommended_movie_posters[0])
    with col2:
        st.text(recommended_movie_names[1])
        st.image(recommended_movie_posters[1])

    with col3:
        st.text(recommended_movie_names[2])
        st.image(recommended_movie_posters[2])
    with col4:
        st.text(recommended_movie_names[3])
        st.image(recommended_movie_posters[3])
    with col5:
        st.text(recommended_movie_names[4])
        st.image(recommended_movie_posters[4])
