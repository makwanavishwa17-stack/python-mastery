

# Mini Project
FILENAME="task.txt"
def create_file():
   try:
        with open(FILENAME,"x") as f:
            pass
        print(f"{FILENAME} File created successfully!")
   except FileExistsError:
        pass
    
def add_data():
    task = input("Enter Task:")
    if task == "":
        print("Task cannot be empty")
    else:
        with open(FILENAME,"a") as f:
            f.write(task + "\n")
        print("Task Writing is successful")

def view_data():
    try:
        with open(FILENAME,"r") as f:
           tasks = f.readlines()
        if not tasks:
            print("There are no tasks yet")
            return
        else:
            for i,task in enumerate(tasks,start=1):
                print(f"{i}.{task.strip()}")
    except FileNotFoundError:
        print("Error: File is not found yet!")
        create_file()

def main():
    create_file()
    while True:
        print("\n1. Add task")
        print("2. View Task")
        print("3. Exit Task")
        choice=input("Enter Your Choice(1-3):").strip()

        if choice == "1":
            add_data()
            break
        elif choice == "2":
            view_data()
            break
        elif choice == "3":
            print("bye")
            break
        else:
            print("Choice is not match")

main()
