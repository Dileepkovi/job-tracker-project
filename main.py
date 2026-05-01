import json

FILE_NAME = "jobs.json"
jobs = []

# Load jobs from file
def load_jobs():
    global jobs
    try:
        with open(FILE_NAME, "r") as file:
            jobs = json.load(file)
    except FileNotFoundError:
        jobs = []

# Save jobs to file
def save_jobs():
    with open(FILE_NAME, "w") as file:
        json.dump(jobs, file)

def show_jobs():
    if not jobs:
        print("\nNo jobs found.")
        return

    print("\nYour Job List:")
    for i, job in enumerate(jobs):
        print(f"{i + 1}. {job['company']} - {job['role']} - {job['status']}")

def add_job():
    company = input("Enter company name: ")
    role = input("Enter role: ")
    status = input("Enter status: ")

    jobs.append({
        "company": company,
        "role": role,
        "status": status
    })

    save_jobs()
    print("Job added successfully!")

def delete_job():
    show_jobs()

    if not jobs:
        return

    try:
        index = int(input("Enter job number to delete: ")) - 1

        if 0 <= index < len(jobs):
            removed = jobs.pop(index)
            save_jobs()
            print(f"Deleted: {removed['company']} - {removed['role']}")
        else:
            print("Invalid number!")

    except ValueError:
        print("Enter a valid number!")

def menu():
    load_jobs()

    while True:
        print("\n===== JOB TRACKER MENU =====")
        print("1. Show Jobs")
        print("2. Add Job")
        print("3. Delete Job")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_jobs()
        elif choice == "2":
            add_job()
        elif choice == "3":
            delete_job()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

menu()