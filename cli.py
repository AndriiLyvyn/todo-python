
from function import get_todos, write_todos, add_todo, show_todos, edit_todo, delete_todo
import time
now = time.strftime("%b %d, %Y %H:%M:%S")
print(now)
while True:
    use_action = input(
        "Use type add, show, delete, edit or exit: "
    )
    use_action = use_action.strip()

    if use_action.startswith("add "):
        add_todo(use_action)

    elif use_action == "show":
        show_todos()

    elif use_action.startswith("edit "):
        edit_todo(use_action)

    elif use_action.startswith("delete "):
        delete_todo(use_action)

    elif use_action == "exit":
        break

    else:
        print("Invalid command.")

print("Bye!")
