#Gabe Ranola
#CIS261 Week 6 MovieGuidePart2
#01302026



MOVIE_FILE = "movies.txt"



def create_movie_file():
    try:
        with open(MOVIE_FILE, "x") as file:
            file.write("Cat on a Hot Tin Roof\n")
            file.write("On the Waterfront\n")
            file.write("Monty Python and the Holy Grail\n")
    except FileExistsError:
        # File already exists — do nothing
        pass



def display_menu():
    print("====================================")
    print("        MOVIE LIST MANAGER")
    print("====================================")
    print("COMMAND MENU")
    print("1  View movie list")
    print("2  Add a movie")
    print("3  Delete a movie")
    print("4  Exit")
    print("====================================")



def load_movies():
    movies = []
    with open(MOVIE_FILE, "r") as file:
        for line in file:
            movies.append(line.strip())
    return movies



def display_movies(movies):
    print("\nMovie List:")
    for i, movie in enumerate(movies, start=1):
        print(f"{i}. {movie}")
    print()



def add_movie(movies):
    title = input("Enter movie title to add: ")
    movies.append(title)
    print(f"'{title}' has been added.\n")



def delete_movie(movies):
    try:
        number = int(input("Enter the number of the movie to delete: "))
        if 1 <= number <= len(movies):
            removed = movies.pop(number - 1)
            print(f"'{removed}' has been deleted.\n")
        else:
            print("Invalid movie number.\n")
    except ValueError:
        print("Invalid input. Please enter a number.\n")


def save_movies(movies):
    with open(MOVIE_FILE, "w") as file:
        for movie in movies:
            file.write(movie + "\n")



def main():
    create_movie_file()
    movies = load_movies()

    display_menu()

    while True:
        command = input("Enter command: ")

        if command == "1":
            display_movies(movies)

        elif command == "2":
            add_movie(movies)
            save_movies(movies)
            display_movies(movies)

        elif command == "3":
            delete_movie(movies)
            save_movies(movies)
            display_movies(movies)

        elif command == "4":
            print("Exiting program.")
            break

        else:
            print("Invalid command. Please try again.\n")


main()