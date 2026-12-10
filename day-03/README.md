# Day 3: How the web talks: HTTP

## Learn
- A request goes in, a response with a status code comes back
- Headers like Content-Security-Policy and X-Frame-Options protect a site
- curl -I shows only the headers

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-security` then `git pull`. Windows: use Ubuntu (WSL); install it once with `wsl --install` in PowerShell (Run as administrator). Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-security.git` (first time only), then `%cd cbc-internship-security` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-03` (it is fine if it is already there).
3. Make the file `day-03/headers.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-03/headers.py`. Colab: start a new cell with the line `%%writefile day-03/headers.py`, paste the script under it and run the cell.
4. `pip install flask` (the practice app uses it).
5. Run it from the repo folder: `python day-03/headers.py`. Colab: `!python day-03/headers.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4).
7. When you run it, it reads the headers of practice-app/app.py.
8. Write in README what each missing header protects against.
9. Finish `day-03/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output.png` and add the line `![output](output.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 3: How the web talks: HTTP"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-security/tree/main/day-03 and check your files are there. Copy that address, paste it in the Day 3 box below and press Send. Day 4 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-security` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Read the HTTP response headers of the practice app and list the missing security headers.

## Run
```
python day-03/headers.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

## What I Built

I built a Python script using Flask's test client to inspect the HTTP response headers of the local practice application.

## What It Printed

The application returned HTTP 200 OK. The script identified five missing security headers.

## What I Learned

I learned that a successful HTTP response does not necessarily mean a website is secure. Security headers provide additional protection against common web attacks.

## Missing Security Headers and Their Purpose

1. **Content-Security-Policy (CSP):** Restricts the sources from which a browser can load content, helping reduce cross-site scripting (XSS) attacks.

2. **X-Frame-Options:** Controls whether a webpage can be embedded in a frame, helping prevent clickjacking.

3. **X-Content-Type-Options:** Prevents browsers from guessing file types (MIME sniffing), reducing certain content-injection risks.

4. **Strict-Transport-Security (HSTS):** Tells browsers to use HTTPS for future connections to the website.

5. **Referrer-Policy:** Controls how much referral information is shared when navigating to another website.

## Output Screenshot

![output](output.png)
