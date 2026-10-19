#Build a small snippet that creates three variables representing a Spotify playlist: playlist_title, number_of_songs, and is_public. Use the id() function to print the memory address of each variable.
playlist_title = "Chill Vibes"
number_of_songs = 25
is_public = True
print("Memory address of playlist_title:", id(playlist_title))
print("Memory address of number_of_songs:", id(number_of_songs))
print("Memory address of is_public:", id(is_public))