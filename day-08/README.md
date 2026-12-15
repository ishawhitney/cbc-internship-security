# Day 8: XSS and Output Escaping

*What I built:* Created a Python demonstration of Cross-Site Scripting (XSS) using unsafe HTML and `html.escape()`.

*What it printed:* The unsafe HTML retained the script tag, while the safe HTML converted it into escaped text. The unsafe check returned `True` and the safe check returned `False`.

*What I learned:* Unescaped user input can cause XSS. Using `html.escape()` prevents HTML markup from being interpreted as code in an HTML text context. Content Security Policy (CSP) provides an additional layer of protection.

## Practical Test

I opened the local practice app at `/comments` and submitted:

```html
<script>alert("hacked")</script> Nice post!
```

The application stored the comment and rendered the script without escaping. When I refreshed the page, the browser executed the JavaScript alert. This confirmed a stored XSS vulnerability.

## Run

```bash
python3 day-08/xss.py
```

## Output

![output](output_day8.png)