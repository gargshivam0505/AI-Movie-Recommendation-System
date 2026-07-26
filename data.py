movies = [
    {
        "title": "Avengers: Endgame",
        "genre": "Action",
        "rating": 8.4,
        "year": 2019,
        "description": "Earth's mightiest heroes unite to defeat Thanos.",
        "poster": "https://upload.wikimedia.org/wikipedia/en/0/0d/Avengers_Endgame_poster.jpg"
    },

    {
        "title": "John Wick",
        "genre": "Action",
        "rating": 7.4,
        "year": 2014,
        "description": "A retired hitman returns for revenge.",
        "poster": "https://upload.wikimedia.org/wikipedia/en/9/98/John_Wick_TeaserPoster.jpg"
    },

    {
        "title": "Interstellar",
        "genre": "Sci-Fi",
        "rating": 8.7,
        "year": 2014,
        "description": "A team travels through a wormhole to save humanity.",
        "poster": "https://upload.wikimedia.org/wikipedia/en/b/bc/Interstellar_film_poster.jpg"
    },

    {
        "title": "Titanic",
        "genre": "Romance",
        "rating": 7.9,
        "year": 1997,
        "description": "A love story aboard the Titanic.",
        "poster": "data:image/jpeg;base64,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"
    },

    {
        "title": "The Notebook",
        "genre": "Romance",
        "rating": 7.8,
        "year": 2004,
        "description": "A timeless romantic drama.",
        "poster": "https://upload.wikimedia.org/wikipedia/en/8/86/Posternotebook.jpg"
    },

    {
        "title": "The Conjuring",
        "genre": "Horror",
        "rating": 8.6,
        "year": 2013,
        "description": "Paranormal investigators help a haunted family.",
        "poster": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQirHQre5W2RqxIimQUYMUAmFKI_rVdtZollscljdSFEX7BIlzvWHKiECU&s"
    },

    {
        "title": "Annabelle",
        "genre": "Horror",
        "rating": 7.0,
        "year": 2014,
        "description": "A terrifying haunted doll story.",
        "poster": "https://upload.wikimedia.org/wikipedia/en/9/90/Annabelle_film_poster.jpg"
    }
]
