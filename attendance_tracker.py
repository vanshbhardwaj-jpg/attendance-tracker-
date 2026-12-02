# Attendance Tracker
# Problem: Colleges need 75% attendance, and it is hard to keep track of
# how many classes I can skip safely. This program does the math for me.

REQUIRED_PERCENT = 75

# dictionary to store data -> subject name : [classes attended, total classes]
subjects = {}


def add_subject():
    name = input("Enter subject name: ").strip().upper()
    if name == "":
        print("Subject name cannot be empty!")
    elif name in subjects:
        print("Subject already exists!")
    else:
        subjects[name] = [0, 0]
        print("Subject", name, "added.")


def mark_attendance():
    if len(subjects) == 0:
        print("No subjects yet. Add one first.")
        return

    name = input("Enter subject name: ").strip().upper()
    if name not in subjects:
        print("Subject not found!")
        return

    choice = input("Were you present? (y/n): ").strip().lower()
    if choice == "y":
        subjects[name][0] = subjects[name][0] + 1
        subjects[name][1] = subjects[name][1] + 1
        print("Marked present.")
    elif choice == "n":
        subjects[name][1] = subjects[name][1] + 1
        print("Marked absent.")
    else:
        print("Invalid input, please type y or n.")


def show_report():
    if len(subjects) == 0:
        print("No subjects yet.")
        return

    print("\n" + "=" * 45)
    print("SUBJECT".ljust(12), "ATTENDED".ljust(10), "TOTAL".ljust(8), "PERCENT")
    print("=" * 45)

    for name in subjects:
        attended = subjects[name][0]
        total = subjects[name][1]
        if total == 0:
            percent = 0
        else:
            percent = attended * 100 / total
        print(name.ljust(12), str(attended).ljust(10), str(total).ljust(8), round(percent, 1), "%")
    print("=" * 45)


def check_status():
    if len(subjects) == 0:
        print("No subjects yet.")
        return

    name = input("Enter subject name: ").strip().upper()
    if name not in subjects:
        print("Subject not found!")
        return

    attended = subjects[name][0]
    total = subjects[name][1]

    if total == 0:
        print("No classes held yet for this subject.")
        return

    percent = attended * 100 / total
    print("\nCurrent attendance in", name, ":", round(percent, 1), "%")

    if percent >= REQUIRED_PERCENT:
        # keep skipping one class at a time until we would fall below 75%
        skip = 0
        while attended * 100 / (total + skip + 1) >= REQUIRED_PERCENT:
            skip = skip + 1
        print("You are safe!")
        print("You can skip", skip, "more class(es) and still stay at", REQUIRED_PERCENT, "% or above.")
    else:
        # keep attending one class at a time until we reach 75%
        need = 0
        while (attended + need) * 100 / (total + need) < REQUIRED_PERCENT:
            need = need + 1
        print("Warning! You are below", REQUIRED_PERCENT, "%.")
        print("You must attend the next", need, "class(es) in a row to reach", REQUIRED_PERCENT, "%.")


# ---------- main program ----------
print("=== ATTENDANCE TRACKER ===")

while True:
    print("\n1. Add subject")
    print("2. Mark attendance")
    print("3. Show report")
    print("4. Can I skip a class?")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_subject()
    elif choice == "2":
        mark_attendance()
    elif choice == "3":
        show_report()
    elif choice == "4":
        check_status()
    elif choice == "5":
        print("Bye! Keep attending classes :)")
        break
    else:
        print("Invalid choice, try again.")
