import streamlit as st
import pickle
import joblib
import nltk
import sklearn
import pandas as pd


 

st.title('MOVIE RECOMMENDATION SYSTEM')

with open('movies.pickle', 'rb') as f:
    movies = pickle.load(f)
movies = movies.reset_index(drop=True)
titles = movies['title'].values

similarity = joblib.load('similarity.joblib')

def recommend(name_movie):
    matches = movies[movies['title'].str.lower() == name_movie.lower()]
    if matches.empty:
        return []
    movie_index = matches.index[0]
    distances = similarity[movie_index]
    movies_list = sorted(enumerate(distances), reverse=True, key=lambda x: x[1])[1:6]
    recommend_movies = []
    for i, _ in movies_list:
        recommend_movies.append(movies.iloc[i].title)
    return recommend_movies   # outside the loop

name_movie = st.selectbox('ENTER THE MOVIE NAME', titles)

if st.button('Recommend'):
    r = recommend(name_movie)
    st.write('The suggested movies are:')
    for i in r:
        st.write(i)