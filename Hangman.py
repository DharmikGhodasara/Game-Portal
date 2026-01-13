import random
import os
class Hangman:
    def __init__(self):
        self.word_list = [
                        "elephant", "giraffe", "kangaroo", "dolphin", "tiger",
                        "zebra", "penguin", "lion", "rabbit", "squirrel",
                        "octopus", "crocodile", "hippopotamus", "panda",
                        "flamingo","whale", "jaguar", "buffalo", "cheetah",
                        "apple", "banana", "cherry","pineapple", "blackberry",
                        "grape", "kiwi", "lemon", "mango","orange", "raspberry",
                        "strawberry", "watermelon", "blueberry", "coconut"
                        ]
        self.stages = [
            """
               ------
               |    |
               |    O
               |   /|\\
               |   / \\
               |    
            --------
            """,
            """
               ------
               |    |
               |    O
               |   /|\\
               |   / 
               |    
            --------
            """,
            """
               ------
               |    |
               |    O
               |   /|\\
               |    
               |    
            --------
            """,
            """
               ------
               |    |
               |    O
               |   /|
               |    
               |    
            --------
            """,
            """
               ------
               |    |
               |    O
               |    |
               |    
               |    
            --------
            """,
            """
               ------
               |    |
               |    O
               |    
               |    
               |    
            --------
            """,
            """
               ------
               |    |
               |    
               |    
               |    
               |    
            --------
            """
        ]

        self.chosen_word = random.choice(self.word_list)
        self.lives = 6
        self.game_over = False
        self.display = []
        for i in range(len(self.chosen_word)):
            self.display.append('_')
        self.play_game() 
        
    def display_word(self):
        for i in self.display:
            print(i,end=" ")   

    def guess_letter(self, letter):
        
        if letter in self.chosen_word:
            for position in range(len(self.chosen_word)):
                if self.chosen_word[position] == letter:
                    self.display[position] = letter
        else:
            self.lives -= 1
            print("Incorrect guess! Lives left:", self.lives)
        
        self.display_word()
        print(self.stages[self.lives])
        
        if "_" not in self.display:
            self.game_over = True
            print("Game over, You win\n")
            input("Press 'Enter' for Next")
            os.system('cls' if os.name == 'nt' else 'clear') 
        
        if self.lives == 0:
            self.game_over = True
            print("Game over, you lose\n")
            print("The word was:", self.chosen_word)
            input("Press 'Enter' for Next")
            os.system('cls' if os.name == 'nt' else 'clear') 
            
    def play_game(self):
        os.system('cls' if os.name == 'nt' else 'clear')         
        print("\nWelcome to Hangman ")
        self.display_word()
        print()
        while not self.game_over:
            guess = input("\nGuess a letter: ").lower()            
            self.guess_letter(guess)

# Hangman().play_game()