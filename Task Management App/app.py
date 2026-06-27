def task():
    tasks = []     # Empty List
    print("---- WELCOME TO THE TASK MANAGEMENT APP ----") #Welcome message

    total_task = int(input("Enter how many task you want to add = ")) 
    for i in range(1, total_task+1):  # Run 1 to total_task
        task_name = input(f"Enter task {i} = ") # Enter task 1 = 
        tasks.append(task_name)

    print(f"Today's tasks are : \n{tasks}")

    while True:
        operation = int(input("Enter\n1-Add\n2-Update\n3-Delete\n4-View\n5-Exit/Stop\n"))
        if operation == 1:
            add = input("Enter task you want to add = ")
            tasks.append(add)
            print(f"Task {add} has been successfully added....")

        elif operation == 2:
            updated_value = input("Enter the task name you want to update = ")
            if updated_value in tasks: # Use of membership operation 
                up = input("Enter new task = ")
                ind = tasks.index(updated_value)
                tasks[ind] = up
                print(f"Updated task {up}")

        elif operation == 3:
            del_val = input("Which task you want to delete = ")
            if del_val in tasks:
                ind = tasks.index(del_val)
                del tasks[ind]
                print(f"Task {del_val} has been deleted...")

        elif operation == 4:
            print(f"Total tasks = {tasks}")

        elif operation == 5:
            print("Thanks for using the app, See you soon")
            break

        else:
            print("Invalid Input, Give input again")


task()
