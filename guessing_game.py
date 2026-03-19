import boto3
import os

# ---------------------------
# ⚡ AWS S3 Configuration
# ---------------------------
S3_BUCKET = "guessing-game-highscores-yourname"  # your bucket
S3_KEY = "highscores.txt"  # file in S3
LOCAL_FILE = "highscores.txt"

s3 = boto3.client('s3')

# ---------------------------
# Load highscores from S3
# ---------------------------
def load_highscores():
    try:
        s3.download_file(S3_BUCKET, S3_KEY, LOCAL_FILE)
        with open(LOCAL_FILE, "r") as f:
            scores = [line.strip() for line in f.readlines()]
        print("Highscores loaded from S3!")
        return scores
    except s3.exceptions.NoSuchKey:
        print("No highscores on S3 yet. Starting fresh!")
        return []
    except Exception as e:
        print("Could not load highscores:", e)
        return []

# ---------------------------
# Save highscores to S3
# ---------------------------
def save_highscores(scores):
    try:
        with open(LOCAL_FILE, "w") as f:
            f.write("\n".join(scores))
        s3.upload_file(LOCAL_FILE, S3_BUCKET, S3_KEY)
        print("Highscores uploaded to S3!")
    except Exception as e:
        print("Could not save highscores:", e)

# ---------------------------
# Game Logic
# ---------------------------
def play_game():
    import random
    print("\n🎯 Welcome to the Number Guessing Game!")
    number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
            attempts += 1
            if guess < number:
                print("Too low!")
            elif guess > number:
                print("Too high!")
            else:
                print(f"🎉 You guessed it in {attempts} attempts!")
                return attempts
        except ValueError:
            print("Please enter a valid integer.")

# ---------------------------
# Main
# ---------------------------
def main():
    highscores = load_highscores()

    attempts = play_game()

    # Add new score and keep top 5 (lowest attempts is best)
    highscores.append(str(attempts))
    highscores = sorted([int(x) for x in highscores])[:5]
    highscores = [str(x) for x in highscores]

    print("\n🏆 Top 5 Highscores:")
    for idx, score in enumerate(highscores, 1):
        print(f"{idx}. {score} attempts")

    save_highscores(highscores)

if __name__ == "__main__":
    main()
