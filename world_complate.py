import random

with open('words.txt', 'r') as f:
    words = f.read().splitlines()

random_word = random.choice(words)
hidden = "_" * len(random_word)

guessed_letters = set()
run = True

print(hidden)

print(random_word)
while run:
    user_input = input("Enter letter or word: ").lower()

    if user_input == random_word:
        print(f"You win! Word was: {random_word}")
        break

    if len(user_input) != 1:
        print("Enter only ONE letter or the whole word")
        continue

    if user_input in guessed_letters:
        print("You already guessed that letter")
        continue

    guessed_letters.add(user_input)

    if user_input in random_word:
        print("Right letter!")

        new_hidden = list(hidden)
        for i in range(len(random_word)):
            if random_word[i] == user_input:
                new_hidden[i] = user_input
        hidden = "".join(new_hidden)

    else:
        print("Wrong letter")

    print(hidden)

    if "_" not in hidden:
        print(f"You win! Word was: {random_word}")
        run = False
