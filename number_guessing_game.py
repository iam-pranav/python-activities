import random

# Pick a secret number between 1 and 50 (or set a fixed number like secret = 27)
secret = random.randint(1, 50)
lives = 5

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 50.")

# 2. while loop -> stops after 5 attempts or when player wins
while lives > 0:
    # 1. int(input()) -> read the player's guess
    guess = int(input("\nEnter your guess: "))
    
    # Check if the player guessed correctly
    if guess == secret:
        print(f"🎉 You win! You guessed the secret number {secret}!")
        break
    
    # Reduce remaining lives on a wrong guess
    lives -= 1
    
    # Calculate how close the guess is using absolute difference
    difference = abs(secret - guess)
    
    # 3. if/elif/else -> hint system
    if difference <= 3:
        print("Hint: 🔥 hot")
    elif difference <= 10:
        print("Hint: 🌡️ warm")
    elif difference <= 20:
        print("Hint: 🥶 cold")
    else:
        print("Hint: 🧊 ice cold")
        
    # 4. for loop -> shows remaining hearts after each wrong guess
    if lives > 0:
        hearts = ""
        for _ in range(lives):
            hearts += "❤️ "
        print(f"Remaining lives: {hearts}")

# 5. win/loss message -> reveals the secret number if attempts run out
if lives == 0:
    print(f"\n💀 Game Over! You ran out of attempts. The secret number was {secret}.")
