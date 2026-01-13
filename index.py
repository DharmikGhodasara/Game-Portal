import Hangman
import game_2048
import Dice_roll
import os

def load_users():
    users = {}
    user = open("users.txt","a+")
    user.seek(0)
    for i in user:
        username,password,phone,email = i.strip().split(" ")
        users[username] = {'password': password,'phone': phone,'email': email}
    user.close()
    return users

def save_user_data(username,password,phone,email,):
    user = open("users.txt","a+")
    user.write(f"{username} {password} {phone} {email} \n")
    user.close()

def valid_password(password):
    u,l,d,s=0,0,0,0
    if len(password)>=8 :
        for i in password:
            if i.isupper():
                u+=1
            elif i.islower():
                l+=1
            elif i.isdigit():
                d+=1
            elif i in "!@#$%^&*()_+-={}[]:;,.<>/?|~`":
                s+=1
    else:
        return False
    if u>0 and l>0 and d>0 and s>0:
        return True
    else:
        return False
            
def valid_phone(phone):
    if len(phone) == 10:
        return True
    else:
        return False

def valid_email(email):
    if "@" in email and "." in email:
        return True
    else:
        return False

class login:
    def __init__(self):
        os.system('cls' if os.name == 'nt' else 'clear')      
        self.users = load_users()
        print("Login\n")
        username = input("Enter username: ")
        password = input("Enter password: ")
        self.check_user(username,password)
        
    def check_user(self,username,password):
        username = username
        password = password

        if username in self.users and self.users[username]['password'] == password:
            print("succsfully login")
            games()
        else:
            print()
            os.system('cls' if os.name == 'nt' else 'clear')      
            print("User not Found ")

class sign_up:
    def __init__(self):
        os.system('cls' if os.name == 'nt' else 'clear')      
        self.users = load_users()
        print("Sign up\n")
        username = input("Enter username: ")
        password = input("Enter password: ")
        phone = input("Enter phone: ")
        email = input("Enter email: ")
        self.check_user(username,password,phone,email)
        
    def check_user(self,username,password,phone,email):
        username = username
        password = password
        phone = phone
        email = email
        if username in self.users:
            os.system('cls' if os.name == 'nt' else 'clear')         
            print("\nUsername already exists")
        elif(valid_password(password) == False):
            os.system('cls' if os.name == 'nt' else 'clear')          
            print("\nInvalid passworld")
        elif(valid_phone(phone) == False):
            os.system('cls' if os.name == 'nt' else 'clear')            
            print("\nInvalid Phone")
        elif(valid_email(email) == False):
            os.system('cls' if os.name == 'nt' else 'clear')      
            print("\nInvalid email")
        else:
            save_user_data(username,password,phone,email)
            self.users[username] = {'password': password,'phone': phone, 'email': email}
            print("\nAccount created successfully, Please log in")
            login()            

class games():
    def __init__(self):
        
        os.system('cls' if os.name == 'nt' else 'clear')  
        while True:
            print("Games\n")
            print("1. Hamgman Game")
            print("2. 2048 Game")
            print("3. Dice roll")
            print("4. Back")

            try:
                choice = int(input("enter your choice: " ))
                if choice == 1:
                    Hangman.Hangman()
                elif choice == 2:
                    game_2048.play_game()
                elif choice == 3:
                    Dice_roll.play_game()
                elif choice == 4:
                    os.system('cls' if os.name == 'nt' else 'clear')      
                    break
                else:
                    print("Invalid choice, Please try again\n")
            except Exception as e:
                print("Error :",e)
            
def main():
    os.system('cls' if os.name == 'nt' else 'clear')  
    
    print("\nWelcome to the Game Portal ")
    while True:
        print()
        print("1. Login")
        print("2. Sign Up")
        print("3. Exit")
            
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                login()
            elif choice == 2:
                sign_up()
            elif choice == 3:
                print()
                print("Thank you \n")
                break
            else:
                print()
                print("Invalid choice. Please try again.")
        except Exception as e:
            print("Error :",e)
            
main()
