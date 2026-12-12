from salary import Salary
import json
import os

file_name = "user_date.json"

def load_date():
    if os.path.exists(file_name):
        with open(file_name, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"username": "", "tasks": []}

def save_date(data):
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)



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

    name = input("Enter your name [ press 'Enter' to keep current]: ").strip()
    if name:
        user_data["username"] = name

    while True:
        task = input("Enter your salary: ").strip()
        if task.isdigit():
            user_data["tasks"].append(int(task))
            break
        else:
            print("Sorry, just number.")
    save_date(user_data)
    current_salary = user_data["tasks"][-1] if user_data["tasks"] else 0
    print("Done! Data saved.")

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

    plan = Salary(current_salary, food, Entertime, health, personal, WorkBus)
    print(f"Current salary: {current_salary}\nFood: {food}\nEntertime: {Entertime}\nHealth: {health}\npersonal: {personal}\nWork & Bus: {WorkBus}")
    print(f"total: {plan.total()}")
    print(f"Remainig salary: {plan.finsh()}")    

if __name__ == "__main__":
    main()