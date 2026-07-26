from data import movies

def recommend(genre):

    recommendation = []

    for movie in movies:

        if movie["genre"] == genre:

            recommendation.append(movie)

    return recommendation