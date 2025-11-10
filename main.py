import seed
from queries import *
from tabulate import tabulate


def show_table(data, headers):
    """Pretty-print"""
    if not data:
        print("No data found.")
        return
    print(tabulate(data, headers=headers, tablefmt="fancy_grid"))


def main():
    # init db
    print("Initializing database...")
    seed.init_db()
    seed.seed_data()
    print("Database ready.\n")

    # main cli menu
    while True:
        print("Task Manager CLI")
        print("────────────────────────────")
        print("1. Show all users")
        print("2. Show tasks by user")
        print("3. Show tasks by status")
        print("4. Update task status")
        print("5. Show users without tasks")
        print("6. Add new task")
        print("7. Show unfinished tasks")
        print("8. Delete task")
        print("9. Find users by email")
        print("10. Update user name")
        print("11. Count tasks by status")
        print("12. Tasks by email domain")
        print("13. Tasks without description")
        print("14. Users with 'in progress' tasks")
        print("15. Users and task counts")
        print("0. Exit")
        print("────────────────────────────")

        choice = input("Select option: ")

        if choice == "1":
            users = get_users()
            show_table(users, ["ID", "Fullname", "Email"])

        elif choice == "2":
            users = get_users()
            show_table(users, ["ID", "Fullname", "Email"])
            user_id = int(input("Enter user id: "))
            tasks = get_tasks_by_user(user_id)
            show_table(tasks, ["Task ID", "Title", "Description", "Status", "User"])

        elif choice == "3":
            status = input("Enter status (new / in progress / completed): ")
            data = get_tasks_by_status(status)
            show_table(data, ["Task ID", "Title", "Description", "Status", "User"])

        elif choice == "4":
            task_id = int(input("Task ID to update: "))
            new_status = input("New status (new / in progress / completed): ")
            update_task_status(task_id, new_status)
            print("Task updated.")

        elif choice == "5":
            data = get_users_without_tasks()
            show_table(data, ["ID", "Fullname", "Email"])

        elif choice == "6":
            title = input("Title: ")
            desc = input("Description: ")
            status = input("Status (new / in progress / completed): ")
            user = int(input("User ID: "))
            add_task(title, desc, status, user)
            print("Task added.")

        elif choice == "7":
            data = get_unfinished_tasks()
            show_table(data, ["Task ID", "Title", "Description", "Status", "User"])

        elif choice == "8":
            task_id = int(input("Task ID to delete: "))
            delete_task(task_id)
            print("Task deleted.")

        elif choice == "9":
            pattern = input("Enter part of email (e.g. example.com): ")
            data = find_users_by_email(pattern)
            show_table(data, ["ID", "Fullname", "Email"])

        elif choice == "10":
            user_id = int(input("User ID to update: "))
            new_name = input("New fullname: ")
            update_user_name(user_id, new_name)
            print("User updated.")

        elif choice == "11":
            data = count_tasks_by_status()
            show_table(data, ["Status", "Total Tasks"])

        elif choice == "12":
            domain = input("Enter email domain (without @): ")
            data = get_tasks_by_email_domain(domain)
            show_table(data, ["Title", "Fullname", "Email", "Status"])

        elif choice == "13":
            data = get_tasks_without_description()
            show_table(data, ["Task ID", "Title", "User", "Status"])

        elif choice == "14":
            data = get_users_with_in_progress_tasks()
            show_table(data, ["User", "Task Title"])

        elif choice == "15":
            data = get_users_and_task_counts()
            show_table(data, ["User", "Total Tasks"])

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
