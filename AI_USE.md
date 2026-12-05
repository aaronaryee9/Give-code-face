## Prompt 1 > Here is my Python program. Build a simple, mobile-friendly web page that does exactly the same thing. Keep every rule, number and condition from my code the same. Don't add new features. > > ```python > # Prompt the user for their score, remove any trailing "%" sign, and convert to float so decimals work > score = float(input("What was your score?: ").rstrip("%"))

## Prompt 2 > Make sure the score input box is a text input that accepts a trailing "%" sign (like "65%") and strips it just like `.rstrip("%")` in my Python code, and center the app in a clean, mobile-friendly card layout. Keep all grading numbers, rules, and conditions identical. - **What it changed:** Updated the input field to accept and strip trailing `%` signs cleanly and centered the grade checker in a card layout. ## Prompt 3 > Style the invalid score message in red so errors stand out clearly, show "You passed!" in green, and show "You need to retake this quiz!" in amber. Do not change any score cutoffs or logic. - **What it changed:** Added color-coded visual feedback (red for invalid scores, green for passing, and amber for retakes) without altering any grading rules.

## Prompt 3 (GitHub Markdown Formatting)
> help me create the test table to put in github

- **What it changed:** Generated the Markdown pipe-table template (`| Test Case | Input | Python (main.py) Output | Web App Output |`) so the five test cases render cleanly in `README.md`.
