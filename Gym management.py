import time
import os
from user import User

def clear_terminal():
    os.system("cls" if os.name == "nt" else "clear")

Users = []

def add_user():
    f_n =input("Enter first name: ")
    l_n = input("Enter last name: ")
    while True:
        id = input("Enter membership ID: ")
        if isvalid_id(id):
            break
        print("It is existing!")
    status = input("Enter membership status, or click enter: ").lower()
    status = "inactive" if status == "" else status 
    return User(f_n, l_n, id, status)

def output_all_members():
    print("Displaying all members......")
    time.sleep(3)
    for user in Users:
        user.output()
        
def search_on_name(name):
    for user in Users:
        if user.first_name == name:
            user.output()

def search_on_id(id):
    for user in Users:
        if user.ID == id:
            user.output()

def isvalid_id(id):
    for user in Users:
        if user.ID == id:
            return False
    return True
   
def search_on_status(status):
    for user in Users:
        if user.status == status :
            user.output()

def search_for():
    print("\nSearch by:\n")
    print("1. Membership ID")
    print("2. First name")
    print("3. Membership status")

    op = int(input("Enter your choice: ")) 
    if op == 1:
        id = input("Enter ID for search: ")
        search_on_id(id)
    elif op == 2:
        f_n = input("Enter first name for search: ")
        search_on_name(f_n)
    elif op == 3:
        status = input("Enter status for search: ")
        search_on_status(status)
    else :
        print("Not found. Try Again")
        time.sleep(5)
        clear_terminal()
        search_for()


while True :
    print("Welcome to Gym membership management!\n\n")
    print("Choose an action:\n")
    print("1. Add new member")
    print("2. Display all members")
    print("3. Search for a member")
    print("4. Exit")

    op = int(input("Enter your choice: "))
    
    if op==1 or op==2 or op== 3 :
        clear_terminal()
    if op==1:
        
        Users.append( add_user() )
        print("Member added successfully!")
    elif op==2:
        output_all_members()
    elif op == 3:
        search_for()
    elif op == 4:
        break
    else :
        print("Invalid choice. Please try again.")
    
    time.sleep(5)
    clear_terminal()
