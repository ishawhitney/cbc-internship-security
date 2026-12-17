# Day 10: Secrets on GitHub

## What I built:
A Python secret scanner that searches Python files for hardcoded passwords, API keys, AWS access keys, private keys, and GitHub tokens.

## What it printed:
The scanner found 3 potential secrets:
- A demo API key in day-10/demo/settings.py.
- A demo AWS access key in day-10/demo/settings.py.
- A hardcoded Flask secret key in practice-app/app.py.

## How to fix:
- Store secrets in environment variables instead of writing them directly in code.
- Keep secrets in a .env file.
- Add .env to .gitignore to prevent accidental uploads.
- If a key is leaked, revoke or rotate it and replace it with a new key.

## What I learned:
I learned that secrets pushed to GitHub can be discovered quickly. Deleting a leaked key is not enough; it must also be rotated.

![output](output_day10.png)
