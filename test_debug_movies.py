#!/usr/bin/env python
import sys
sys.path.insert(0, '/path/to/app')

from app import data_provider

movies = data_provider.get_all_movies()
if movies:
    print('First 3 movies:')
    for i, movie in enumerate(movies[:3]):
        print(f'\n  Movie {i+1}:')
        print(f'    MovieID: {movie.get("MovieID")}')
        print(f'    Title: {movie.get("Title")}')
else:
    print('No movies found')
