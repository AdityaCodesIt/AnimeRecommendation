import streamlit as st
import pickle

anime = pickle.load(open('anime_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

def recommend(anime_name):

    anime_index = anime[anime['Name'] == anime_name].index[0]

    distances = similarity[anime_index]

    anime_list = sorted(
        list(enumerate(distances)),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    names = []
    posters = []

    for i in anime_list:
        names.append(anime.iloc[i[0]]['Name'])
        posters.append(anime.iloc[i[0]]['Image URL'])

    return names, posters


st.title("Anime Recommendation System")

selected_anime = st.selectbox(
    "Select an Anime",
    anime['Name'].values
)

if st.button("Recommend"):

    names, posters = recommend(selected_anime)

    cols = st.columns(5)

    for idx, col in enumerate(cols):
        with col:
            st.image(posters[idx])
            st.write(names[idx])