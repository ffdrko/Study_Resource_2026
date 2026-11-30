# Bitwise OR operator
todo = []

while True:
    user_action = input("Type add, show, or exit: ")
    user_action = user_action.strip()

    match user_action:
        case "add":
            todo_item = input("Enter a to-do item: ")
            todo.append(todo_item)
        case "show" | "display":
            for item in todo:
                print(item)
        case "exit":
            break
        case _:
            print("Invalid command. Please try again.")