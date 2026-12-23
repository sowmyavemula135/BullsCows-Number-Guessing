import random as r

class Game:

    def __init__(self):
        self.name = input("Enter your name: ")

        print(f"\n🎮 Welcome {self.name} to the Cow and Bull Game!")

        while True:
            self.play()

            again = input("\nDo you want to play again? (yes/no): ").lower()

            if again != "yes":
                print(f"\nThank you for playing, {self.name}! 👋")
                break

    def play(self):

        print("\n========== COW AND BULL GAME ==========")

        print("\nChoose difficulty level:")
        print("1. Easy   - 15 attempts")
        print("2. Medium - 10 attempts")
        print("3. Hard   - 5 attempts")

        while True:
            level = input("Enter your choice (1/2/3): ")

            if level == "1":
                attempts = 15
                break
            elif level == "2":
                attempts = 10
                break
            elif level == "3":
                attempts = 5
                break
            else:
                print("Invalid choice! Try again.")

        secret = str(r.randint(100, 999))

        counting = 0
        history = []

        print("\nI have selected a secret three-digit number!")

        print("\n💡 HINTS:")
        print("🐂 Bull = Correct digit in correct position")
        print("🐄 Cow  = Correct digit in wrong position")

        while counting < attempts:

            print(f"\nAttempts remaining: {attempts - counting}")

            guess = input("Enter your guess: ")

            if len(guess) != 3 or not guess.isdigit() or guess[0] == "0":
                print("❌ Please enter a valid three-digit number!")
                continue

            counting += 1

            if guess == secret:
                score = (attempts - counting + 1) * 10

                print(f"\n🎉 Congratulations {self.name}!")
                print(f"✅ You guessed the number {secret}!")
                print(f"🎯 Attempts used: {counting}")
                print(f"🏆 Your score: {score}")

                break

            bulls = 0
            cows = 0

            for i in range(3):
                if guess[i] == secret[i]:
                    bulls += 1

            for digit in set(guess):
                cows += min(guess.count(digit), secret.count(digit))

            cows -= bulls

            print(f"🐂 Bulls: {bulls}")
            print(f"🐄 Cows: {cows}")

            history.append((guess, bulls, cows))

            print("\n📜 Guess History:")

            for g, b, c in history:
                print(f"{g} -> {b} Bulls, {c} Cows")

        else:
            print(f"\n😢 Sorry {self.name}!")
            print("You have used all your attempts.")
            print(f"The secret number was {secret}.")

obj = Game()