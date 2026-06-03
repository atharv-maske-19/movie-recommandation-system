import pickle
import streamlit as st
import requests

# Load model files
movies = pickle.load(open('model/movie_list.pkl', 'rb'))
similarity = pickle.load(open('model/similarity.pkl', 'rb'))

# Put your OMDb API key here
API_KEY = "110a57e7"


# Fetch poster from OMDb
def fetch_poster(movie_name):
    try:
        url = f"http://www.omdbapi.com/?t={movie_name}&apikey={API_KEY}"

        response = requests.get(url, timeout=10)
        data = response.json()

        if data.get("Poster") and data["Poster"] != "N/A":
            return data["Poster"]

    except:
        pass

    return "https://via.placeholder.com/300x450?text=No+Poster"


# Recommendation function
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movies = []
    recommended_posters = []

    for i in distances[1:6]:
        movie_name = movies.iloc[i[0]]['title']

        recommended_movies.append(movie_name)

        recommended_posters.append(
            fetch_poster(movie_name)
        )

    return recommended_movies, recommended_posters


# Streamlit UI
st.title("🎬 Movie Recommendation System")

selected_movie = st.selectbox(
    "Select Movie",
    movies['title'].values
)

if st.button("Show Recommendation"):

    names, posters = recommend(selected_movie)

    col1, col2, col3, col4, col5 = st.columns(5)

    cols = [col1, col2, col3, col4, col5]

    for i in range(5):
        with cols[i]:
            st.image(posters[i], use_container_width=True)
            st.write(names[i])