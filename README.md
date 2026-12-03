<<<<<<< HEAD
# Coding Bootcamp Leaderboard and Streak Tracker

A beginner-friendly Python program that totals problem-solving points, tracks challenge-day streaks, checks recent activity, and prints a leaderboard.

## Features

- Easy problems earn 10 points, Medium earn 25, and Hard earn 50.
- Stores a score and unique challenge days for each user during one run.
- Calculates each user's current and longest consecutive challenge-day streak.
- Marks a user active when a submission date is today or yesterday.
- Ranks users by total score, then by longest streak.
- Re-prompts when the user enters an invalid difficulty, date, or number.

## Run it

1. Install Python 3 if it is not already installed.
2. Open this folder in VS Code.
3. Open the VS Code terminal and run:

   ```text
   python main.py
   ```

   On some Windows setups, use `py main.py` instead.

4. Enter the number of submissions. For each submission, enter the user ID, challenge day number, date solved, and difficulty.

Dates must use `YYYY-MM-DD`, for example `2026-12-03`. Challenge day numbers should increase by one for consecutive challenge days. If a user solves more than one problem on the same challenge day, each problem adds points but that day counts only once toward a streak.

## How ranking works

Users are sorted from highest to lowest total score. If two users have the same score, the user with the longer longest streak ranks first.

## Current limitation

Submissions are kept in memory while the program runs. They are not saved after it closes, so each run starts with an empty tracker.
=======
# myfirstpythonproject
CODING-BOOTCAMP-TRACKER
>>>>>>> db1a18c6c95dccca551876a3785bfa0aab01bcf2
