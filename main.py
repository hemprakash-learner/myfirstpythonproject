from datetime import date, timedelta


POINTS = {
    "Easy": 10,
    "Medium": 25,
    "Hard": 50,
}


def read_integer(prompt, minimum):
    """Read a whole number that is at least minimum."""
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if number < minimum:
            print(f"Please enter a number that is {minimum} or greater.")
            continue

        return number


def read_user_id():
    """Read a user ID and reject a blank answer."""
    while True:
        user_id = input("User ID: ").strip()
        if user_id:
            return user_id
        print("User ID cannot be blank.")


def read_date():
    """Read a date in YYYY-MM-DD format."""
    while True:
        date_text = input("Date solved (YYYY-MM-DD): ").strip()
        try:
            return date.fromisoformat(date_text)
        except ValueError:
            print("Use YYYY-MM-DD, for example 2026-12-03.")


def read_difficulty():
    """Read a valid problem difficulty."""
    while True:
        difficulty = input("Difficulty (Easy, Medium, Hard): ").strip().title()
        if difficulty in POINTS:
            return difficulty
        print("Please enter Easy, Medium, or Hard.")


def longest_streak(day_numbers):
    """Return the longest run of consecutive challenge day numbers."""
    if not day_numbers:
        return 0

    sorted_days = sorted(day_numbers)
    longest = 1
    current = 1

    for index in range(1, len(sorted_days)):
        if sorted_days[index] == sorted_days[index - 1] + 1:
            current += 1
        else:
            current = 1

        if current > longest:
            longest = current

    return longest


def current_streak(day_numbers, recent_day_numbers):
    """Count consecutive challenge days ending in recent activity."""
    if not recent_day_numbers:
        return 0

    days = set(day_numbers)
    day_number = max(recent_day_numbers)
    streak = 0

    while day_number in days:
        streak += 1
        day_number -= 1

    return streak


def main():
    today = date.today()
    yesterday = today - timedelta(days=1)
    users = {}

    submission_count = read_integer("How many submissions? ", 0)

    for _ in range(submission_count):
        print("\nEnter submission details:")
        user_id = read_user_id()
        day_number = read_integer("Challenge day number: ", 1)
        solved_date = read_date()
        difficulty = read_difficulty()

        if user_id not in users:
            users[user_id] = {
                "score": 0,
                "days": set(),
                "dates": set(),
                "recent_days": set(),
            }

        user = users[user_id]
        user["score"] += POINTS[difficulty]
        user["days"].add(day_number)
        user["dates"].add(solved_date)

        if solved_date == today or solved_date == yesterday:
            user["recent_days"].add(day_number)

    # Sort by score first and longest streak second, both highest first.
    leaderboard = sorted(
        users.items(),
        key=lambda item: (
            item[1]["score"],
            longest_streak(item[1]["days"]),
        ),
        reverse=True,
    )

    print("\nCODING BOOTCAMP LEADERBOARD")

    if not leaderboard:
        print("No submissions recorded.")
        return

    for rank, (user_id, user) in enumerate(leaderboard, start=1):
        active = today in user["dates"] or yesterday in user["dates"]
        active_text = "Yes" if active else "No"

        if active:
            streak_now = current_streak(user["days"], user["recent_days"])
        else:
            streak_now = 0

        streak_longest = longest_streak(user["days"])

        print(
            f"{rank}. User {user_id}"
            f" | Score: {user['score']}"
            f" | Current streak: {streak_now}"
            f" | Longest streak: {streak_longest}"
            f" | Active today/yesterday: {active_text}"
        )


if __name__ == "__main__":
    main()
