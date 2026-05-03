import json
import os

def load_movies():
    if not os.path.exists('movies.json'):
        return []

    with open('movies.json', 'r') as file:
        # print(file.read())
        # print(type(file.read()))
        return json.load(file)

# result = load_movies()
# print(result)
# print(type(result))

def save_movies(movies):
    with open('movies.json', 'w') as file:
        json.dump(movies, file, indent=4)

def add_movie(new_movie, all_movies):
    all_movies.append(new_movie)
    save_movies(all_movies)

    return all_movies

def find_movie_by_name(name:str , all_movies: list) -> list or None:
    for movie in all_movies:
        if movie["name"] == name:
            return movie

    return None


def handle_add_movie():
    all_movies = load_movies()
    while True:
        new_movie_name = input("Enter new movie name: ")
        if find_movie_by_name(new_movie_name, all_movies):
            print(f'Movie "{new_movie_name}" already exists!')
            continue
        if new_movie_name == 'exit'
            print('Exiting...')
            break
        else:
            print('ok')
            break

    new_movie = {
        'name': new_movie_name,
        'ratings': {}
    }
    add_movie(new_movie, load_movies())

    print(f'Movie {new_movie_name} added.')

def delete_movie(movie, all_movies):
    all_movies.remove(movie)
    save_movies(all_movies)

    return all_movies

def handle_delete_movie():
    all_movies = load_movies()

    while True:
        movie_name = input("Enter movie name for deletion or exit: ")
        if movie_name == 'exit':
            print('Exiting...')
            break

        movie = find_movie_by_name(movie_name, all_movies)

        if not movie:
            print(f'Movie "{movie_name}" does not exist!')
            continue

def get_average_rating(ratings):
    if not ratings:
        return None
    total = sum(ratings.values())
    count = len(ratings)
    return total / count



def list_movies(movies):
    if not movies:
        print('No movies found.')
        return

    sorted_movies = sorted(movies, key=lambda movie: movie["name"].lower())
    print(f'-' * 57)
    print(f' | {'Movies':<30} | {'Rating':>20} |')
    print(f'-' * 57)

    for movie in sorted_movies:
        average = get_average_rating(movie["ratings"])




# movie = find_movie_by_name('Interstellar')


# # result = load_movies()
# # print(result)
#
# all_movies = load_movies()
#
# new_movie = {
#     'name': 'Dune4',
#     'ratings': {}
# }
#
# # all_movies.append(new_movie)
# save_movies(all_movies)
#
# for movie in all_movies:
#     if movie["name"] == "Dune4":
#         print(movie)
#
# print(all_movies[1])

