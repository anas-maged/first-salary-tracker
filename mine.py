from salary import Salary
import json
import os
import time

file_name = "user_data.json"

def load_date():
    if os.path.exists(file_name):
        with open(file_name, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"username": "", "tasks": []}

def save_date(data):
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")



def main():
    user_data = load_date()
    print("=== Saved Data ===")
    if user_data["username"]:
        print(f"Username: {user_data['username']}")
    else:
        print("Username: not set yst")
    if user_data["tasks"]:
        print("Saved salaries:", user_data["tasks"])
    else:
        print("Saved salarises: None")
    print("================")
    while True:
        name = input("Enter your name [ press 'Enter' to keep current]: ").strip()
        if name:
            user_data["username"] = name
            save_date(user_data)
            break
        else:
            if user_data["username"] :
                break
            else:
                print("Invailad.Pleas enter your name.")
        

    while True:
        task = input("Enter your salary: ").strip()
        if task.isdigit():
            user_data["tasks"] = (int(task))
            break
        else:
            print("Sorry, just number.")
    save_date(user_data)
    print("Done! Data saved.")
    time.sleep(1.3)
    clear_screen()

    while True:
        food = input("How much is the 'food' [number]? ")
        if food.isdigit():
            user_data['tasks'] = [int(task)]
            food = int(food)
            break
        else:
            print("Sorry,just number.")

    while True:
        Entertime = input("How much is the 'Entertime' [just number]? ")
        if Entertime.isdigit():
            Entertime = int(Entertime)
            break
        else:
            print("Sorry,just number.")
    while True:
        health = input("How much is the 'health' [just number]? ")
        if health.isdigit():
            health = int(health)
            break
        else:
            print("Sorry,just number.")
    while True:
        personal = input("How much is the 'personsl' [just number]? ")
        if personal.isdigit():
            personal = int(personal)
            break
        else:
            print("Sorry,just number.")
    while True:
        WorkBus = input("How much is the 'Work & Bus'? ")
        if WorkBus.isdigit():
            WorkBus = int(WorkBus)
            break
        else:
            print("Sorry,just number.")
    time.sleep(1.3)
    clear_screen()
    task = int(task)
    plan = Salary(task, food, Entertime, health, personal, WorkBus)
    print(f"total: {plan.total()}")
    print(f"Remainig salary: {plan.finsh()}")   
    time.sleep(3.5)
    clear_screen()
    while True:
        print("1. Quit.")
        print("2. View all details.")
        print("3. View fish total.")
        choose = input("[1 or 2 or 3]: ").strip()
        if choose == "1"  :
            clear_screen()
            exit()
        elif choose == "2":
            clear_screen()
            print(f"Current salary: {task}\nFood: {food}\nEntertime: {Entertime}\nHealth: {health}\npersonal: {personal}\nWork & Bus: {WorkBus}")
            time.sleep(2.2)
            clear_screen()
            print("1. Back")
            print("2. Quit")
            choose_2 = input("Choose [ 1 or 2 ]: ")
            if choose_2 == "1":
                clear_screen()
                continue
            elif choose_2 == "2":
                clear_screen()
                exit()
        elif choose == "3":
            clear_screen()
            print(f"total: {plan.total()}")
            print(f"Remainig salary: {plan.finsh()}")   
            time.sleep(2.2)
            clear_screen()
            print("1. Back")
            print("2. Quit")
            choose_2 = input("Choose [ 1 or 2 ]: ")
            if choose_2 == "1":
                clear_screen()
                continue
            elif choose_2 == "2":
                clear_screen()
                exit()
        else:
            print("Invailad choose.")
            

if __name__ == "__main__":
    main()

      