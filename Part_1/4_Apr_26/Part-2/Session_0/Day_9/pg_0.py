while True:
    user_action = input("Tpye add, show, edit, complete or exit: ")

    if "add" in user_action:
        todo_item = user_action[4:] + "\n"

        with open("File/todo_list.txt", "r") as file:
            todos = file.readlines()

        todos.append(todo_item)

        with open("File/todo_list.txt", "w") as file:
            file.writelines(todos)
    
    if "show" in user_action:
        with open("File/todo_list.txt", "r") as file:
            todos = file.readlines()

        for index, item in enumerate(todos):
            item = item.strip("\n")
            print(f"{index + 1}. {item}")
    
    if "edit" in user_action:
        number = int(input("Number of the todo to edit: "))
        number = number - 1

        with open("File/todo_list.txt", "r") as file:
            todos = file.readlines()

        new_todo = input("Enter a new todo: ")
        todos[number] = new_todo + "\n"

        with open("File/todo_list.txt", "w") as file:
            file.writelines(todos)
    
    if "complete" in user_action:
        number = int(input("Number of the todo to complete: "))
        number = number - 1

        with open("File/todo_list.txt", "r") as file:
            todos = file.readlines()

        todos.pop(number)

        with open("File/todo_list.txt", "w") as file:
            file.writelines(todos)
    if "exit" in user_action:
        break