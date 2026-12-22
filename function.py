


def get_todos(filepath='todos.txt'):
    try:
        with open(filepath, 'r') as file:
            todos_local = file.readlines()
        return todos_local
    except FileNotFoundError:
        return []


def write_todos(todos_arg, filepath='todos.txt'):
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)


def add_todo(use_action, filepath='todos.txt'):
    todo = use_action[4:]

    todos_local = get_todos(filepath)
    todos_local.append(todo + '\n')

    write_todos(todos_local, filepath)


def show_todos(filepath='todos.txt'):
    todos_local = get_todos(filepath)

    new_todos = [item.strip() for item in todos_local]

    for index, item in enumerate(new_todos):
        print(f"{index + 1} - {item}")


def edit_todo(use_action, filepath='todos.txt'):
    try:
        number = int(use_action[5:])

        todos_local = get_todos(filepath)

        if number < 1 or number > len(todos_local):
            print('Todo number does not exist.')
            return

        new_todo = input("Enter new todo: ")
        todos_local[number - 1] = new_todo + '\n'

        write_todos(todos_local, filepath)

    except ValueError:
        print('Your command is not valid.')


def delete_todo(use_action, filepath='todos.txt'):
    try:
        number = int(use_action[7:])

        todos_local = get_todos(filepath)

        if number < 1 or number > len(todos_local):
            print('Todo number does not exist.')
            return

        todos_local.pop(number - 1)

        write_todos(todos_local, filepath)

    except ValueError:
        print('Your command is not valid.')
