#Build a Python script that asks the user to enter a word (like a song name), then uses a for loop to print each character on a new line, but only if the character is a vowel (a, e, i, o, u).<br><br><em><strong>Constraint:</strong> Do not use the 'in' operator inside your if statement — use multiple '==' checks instead.</em>word = input("Enter a word: ")
word = input("Enter a word: ")
for character in word:
    if (
        character.lower() == "a"
        or character.lower() == "e"
        or character.lower() == "i"
        or character.lower() == "o"
        or character.lower() == "u"
        ):
        print(character)