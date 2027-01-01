tasks = []

def add_task():
    tasks.append(input("Enter task: "))
    print("Task added")

def view_tasks():
    for i, t in enumerate(tasks, 1):
        print(i, t)

def delete_task():
    view_tasks()
    n = int(input("Task number to delete: "))
    tasks.pop(n - 1)
    print("Task deleted")

while True:
    choice = input("1.Add 2.View 3.Delete 4.Exit : ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        break
