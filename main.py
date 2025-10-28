TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

users = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123",   
}

def separator():
    print("-" * 40)


username = input("username: ")


password = input("password: ")


separator()

if username in users and users[username] == password:
    print(f"Welcome to the app, {username}")
    print(f"We have {len(TEXTS)} texts to be analyzed.")

    separator()

elif username not in users:
    print("Unregistered user, terminating the program.")
    exit()

else:
    print("Incorrect password!")
    exit()

text_number = input(f"Enter a number between 1 and {len(TEXTS)} to select: ")
if not text_number.isdigit():
    print("Incorrect input! Enter a number.")
    exit()

text = TEXTS[int(text_number) - 1]

words = text.split()
total_words = len(words)
upper_words = 0
capitalized_words = 0
lower_words = 0
numbers = 0
sum_numbers = 0
lenghts = {}

for word in words:
    if word.istitle():
        capitalized_words += 1
    if word.isupper():
        upper_words += 1
    if word.islower():
        lower_words += 1
    if word.isdigit():
        numbers += 1
        sum_numbers += int(word)

    word_lenghts = len(word)
    if word_lenghts > 0:
        if word_lenghts in lenghts:
            lenghts[word_lenghts] += 1
        else:
            lenghts[word_lenghts] = 1

separator()

print(f"There are {total_words} words in the selected text.")
print(f"There are {capitalized_words} titlecase words.")
print(f"There are {upper_words} uppercase words.")
print(f"There are {lower_words} lowercase words.")
print(f"There are {numbers} numeric strings.")
print(f"The sum of all the numbers: {sum_numbers}")

separator()

print("LEN|   OCCURRENCES   |NR.")

separator()

for word_lenghts in sorted(lenghts):
    print(
        f"{word_lenghts:3}| "
        f"{'*' * lenghts[word_lenghts]:20}| "
        f"{lenghts[word_lenghts]}"
    )