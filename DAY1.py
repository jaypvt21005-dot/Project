import datetime  # Date aur time ko manage karne ke liye
import os        # File aur directory operations ke liye

# Configuration: Humari notes file ka naam
FILE_NAME = "notes.txt"

def save_note(note_content):
    """
    Function jo note ko timestamp ke saath file mein append karta hai.
    """
    # 1. Current date aur time ko [YYYY-MM-DD HH:MM:SS] format mein laana
    timestamp = datetime.datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    
    # 2. Final note string banana
    formatted_note = f"{timestamp} - {note_content}\n"
    
    # 3. File Handling: File ko 'a' (append) mode mein open karna
    try:
        # 'with' statement use karne se file automatic close ho jaati hai.
        with open(FILE_NAME, 'a') as file:
            file.write(formatted_note) # Data file mein likhna
        
        print(f"\n✅ Note successfully saved to {FILE_NAME}!")
        
    except Exception as e:
        print(f"\n❌ Error saving note: {e}")

def main():
    """
    Main program logic ko handle karta hai.
    """
    print("--- Personal Organizer: Notes Module (Day 1) ---")
    
    # User se input lena
    user_input = input("Enter your note/thought for today: \n> ")
    
    # Check karna ki note khaali toh nahi hai
    if user_input.strip():
        save_note(user_input)
    else:
        print("Note cannot be empty. Please try again.")

# Code execution yahan se shuru hota hai (Best practice)
if __name__ == "__main__":
    # Ensure notes.txt file exists. Agar nahi hai toh banao.
    if not os.path.exists(FILE_NAME):
        open(FILE_NAME, 'a').close()
        
    main()