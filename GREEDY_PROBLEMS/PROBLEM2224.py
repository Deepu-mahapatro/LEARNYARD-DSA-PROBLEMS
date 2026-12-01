#MINIMUM NUMBER OF OPERATIONS TO CONVERT TIME 


def convertTime(current: str, correct: str) -> int:
    # Step 1: Convert the time from HH:MM into total minutes.
    current_hours, current_minutes = map(int, current.split(":"))
    correct_hours, correct_minutes = map(int, correct.split(":"))

    current_total = current_hours * 60 + current_minutes
    correct_total = correct_hours * 60 + correct_minutes

    # Step 2: Calculate the total minutes we need to add.
    difference = correct_total - current_total

    # Step 3: Available operation sizes, from largest to smallest.
    operations = [60, 15, 5, 1]

    # Count the minimum number of operations.
    count = 0

    # Step 4: Greedily use the largest possible operation first.
    for minutes in operations:
        count += difference // minutes
        difference %= minutes

    # Step 5: Return the total number of operations.
    return count


# Example
current = "02:30"
correct = "04:35"

answer = convertTime(current, correct)

print("Minimum operations:", answer)
