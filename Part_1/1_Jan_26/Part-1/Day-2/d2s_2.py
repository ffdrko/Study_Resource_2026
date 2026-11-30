user_promt = "Enter a todo: "
todo_list = []

while True:
    todo_item = input(user_promt)
    todo_list.append(todo_item.capitalize())
    print(todo_list)