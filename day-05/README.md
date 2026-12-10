# Day 5: File integrity checker

**What I built:** Created a Python file integrity checker using SHA-256 fingerprints to detect new, changed, and deleted files.

**What it printed:** Detected a new file, a modified configuration file, and a deleted file. A separate manual test also detected changes to notes.txt.

**What I learned:** SHA-256 creates a fingerprint based on file contents. Comparing saved fingerprints with current fingerprints helps identify unexpected file modifications.

## Manual test

I manually edited notes.txt after saving the baseline. The comparison detected config.txt and notes.txt as CHANGED and old.txt as DELETED.

## Output

![output](output.png)
