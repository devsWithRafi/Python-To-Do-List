my_task = [] 

# Adding task
def add_task():
    take_tasks = input("Enter your task: ")
    my_task.append({"Tasks": take_tasks, "Status": "Pending"})
    print(f"✔ Your '{take_tasks}' has been added succesfully!")

# Removing task
def remove_task():
    if len(my_task) == 0:
        print("❌ Task are Empty, Please add some task first!")
    else:
        search_index = int(input("Enter the number of task you want to remove: "))
        try:
            delete_task = my_task.pop(search_index - 1)
            print(f"✔ Task '{delete_task['Tasks']}' removed successfully!")
        except IndexError:
            print(f"❌ '{search_index}' Invalid index. Please try again.")

# View all tasks
def view_task():
    if len(my_task) == 0:
        print("❌ Task are Empty, Please add some task first!")
    else:
        print("\n📝Your Total task: ")
        for index, value in enumerate(my_task, 1):
                print(f"Task- {index}: {value["Tasks"]} - {value["Status"]}")

# Mark task
def mark_task():
    if len(my_task) == 0:
        print("❌ Task are Empty, Please add some task first!")
    else:
        try:
            get_mark_index = int(input("Enter yours doned task: ")) - 1
            if 0 <= get_mark_index < len(my_task):
                my_task[get_mark_index]["Status"] = "Done ✔"
                print(f"✔ Your '{my_task[get_mark_index]["Tasks"]}' has been marked as Done")
            else:
                print('❌ Invalid task number!')
        except Exception as e:
            print(f"Error: {e}")

while True:
    print("\n======== To-Do List ========")
    print(
        "1. Add Task\n"
        "2. Delete Task\n"
        "3. View Task\n"
        "4. Mark Task\n"
        "5. Exit"
    )
    
    try:
        choice = int(input("Enter your choice: "))
        if choice == 1: add_task()
        elif choice == 2: remove_task()
        elif choice == 3: view_task()
        elif choice == 4: mark_task()
        elif choice == 5: print("Exited") ,exit() # or break
        else: print(f"❌ '{choice}' Invalid command")
    except Exception as e:
        print(f"Error: {e}")
