import os
import sys
import random
import time

answer = ["Oui", "Non", "Probablement", "Probablement pas", "Je ne sais pas", "Paye moi pour savoir", "Scuse moi tu peux répéter stp ?", "Absolument", "Jamais", "J'ai pas envie de répondre"]

VERSION = "1.0.0"
AUTHOR = "@sayohelloworld"

def clear():
    os.system('cls')

def banner():
    print(r"""
                           
 ▄▄▄▄▄▄  ▄▄          ▄▄ ▄▄ 
███▀▀███ ██          ██ ██ 
 ██▄▄██  ████▄  ▀▀█▄ ██ ██ 
███  ███ ██ ██ ▄█▀██ ██ ██ 
▀██████▀ ████▀ ▀█▄██ ██ ██ 

       MAGIC 8BALL
""")
    print(f"       Version {VERSION}")
    print(f"       Developed by {AUTHOR}")
    print("=" * 50)

def credits():
    clear()
    banner()

    print("\nCREDITS")
    print("-" * 50)
    print(f"Project      : Discord Username Checker")
    print(f"Developer    : {AUTHOR}")
    print(f"Version      : {VERSION}")
    print("Language     : Python")
    print("HTTP Library : Requests")
    print("-" * 50)

    input("\nPress ENTER to return...")

def check_single():
    while True:
        clear()
        banner()

        print("\nASK THE MAGIC 8BALL")
        print("-" * 50)

        question = input("\nAsk your question: ")

        if not question.strip():
            input("\nYou must enter a question. Press ENTER...")
            continue

        print("\nThinking")
        time.sleep(2)

        result = random.choice(answer)

        print("\n" + "=" * 50)
        print(f"Question : {question}")
        print(f"Answer: {result}")
        print("=" * 50)

        print("\n[1] Ask another question")
        print("[2] Return to main menu")

        choice = input("\nSelect an option: ")

        if choice == "2":
            break

def menu():
    while True:
        clear()
        banner()

        print("\nMAIN MENU")
        print("-" * 50)
        print("[1] Ask a question")
        print("[2] Credits")
        print("[3] Exit")
        print("-" * 50)

        choice = input("\nSelect an option:")

        if choice == "1":
            check_single()
        elif choice == "2":
            credits()
        elif choice == "3":
            sys.exit()
        else:
            input("\nInvalid option. Press ENTER to continue...")

if __name__ == "__main__":
    menu()