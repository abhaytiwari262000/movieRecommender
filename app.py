import streamlit as st
import pickle



movies_list = pickle.load(open('movies.pkl','rb'))

similarity = pickle.load(open('similarity.pkl','rb'))


def getIndex(movie_list,selected_movie):

    for index,movie in enumerate(movie_list):

        if movie == selected_movie:

            return index


def recommend(movie):

    # index = movies_list[movies_list['title'] == select_movie_name].index[0]

    index = getIndex(movies_list,movie)

    print(index)

    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    return distances[1:6]


movies_list = movies_list['title'].values
st.title('Movie Recommender System')

select_movie_name = st.selectbox(
    "Name the Movie",
    movies_list
)

print(select_movie_name)
recommend(select_movie_name)

if (st.button("Recommend")):
    recommended_movies=recommend(select_movie_name)
    for movie in recommended_movies:

        st.write(movies_list[movie[0]])