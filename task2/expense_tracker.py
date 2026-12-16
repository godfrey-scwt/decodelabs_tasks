total = 0

while True:
    entry = input("Enter expense (or 'quit'): ")

    if entry == "quit":
        break

    try:
        expense = int(entry)
        total += expense
        print("Running total:", total)
    except ValueError:
        print("Invalid Data")

print("FINAL TOTAL:", total)
