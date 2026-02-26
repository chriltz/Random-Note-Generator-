import random

NOTES = [
    "C", "C#", "Db", "D", "D#", "Eb", "E",
    "F", "F#", "Gb", "G", "G#", "Ab", "A",
    "A#", "Bb", "B", "E#", "Fb", "B#", "Cb"
]   

def main():  
    print("Welcome to the random note generator!")
    while True: 
        user_input = input("Press Enter to generate a random note, or type 'exit' to quit: ")

        if user_input.lower () == 'exit':
            print("Goodbye!")   
            break

        note = random.choice(NOTES)
        print(f"Your random note is: {note}")

if __name__ == "__main__":
    main()