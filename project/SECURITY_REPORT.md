# Security Assessment Report
## Project: Secure a Small Flask Web Application

### 1. Objective

The objective of this project was to assess a deliberately vulnerable Flask web application, identify its security weaknesses, implement appropriate fixes, and verify the results using the internship-provided security scanner.

### 2. Scope

The assessment covered:

- Original application: `practice-app/app.py`
- Remediated application: `practice-app-fixed/app.py`
- Security scanner: `day-12/find_issues.py`

The assessment focused on seven security findings identified by the project rubric.

### 3. Identified vulnerabilities and remediation

| No. | Security finding | Severity | Remediation |
|---|---|---|---|
| 1 | SQL Injection on `/login` | High | Replaced dynamically constructed SQL with a parameterised query. |
| 2 | Reflected XSS on `/search` | Medium | Escaped user-supplied search text before rendering HTML. |
| 3 | Stored XSS on `/comments` | High | Escaped stored comment content before displaying it. |
| 4 | Unprotected `/admin` route | High | Added an administrator session check and returned HTTP 403 for unauthorised access. |
| 5 | Debug mode or exposed secret | High | Removed the hardcoded secret, used an environment variable with a random fallback, and disabled debug mode by default. |
| 6 | Missing security headers | Medium | Added Content-Security-Policy, X-Frame-Options, X-Content-Type-Options and Referrer-Policy. |
| 7 | Plain-text passwords | High | Used Werkzeug password hashing and password verification functions. |

### 4. Before-remediation evidence

The internship-provided scanner was executed against the original application:

Command:

`python day-12/find_issues.py practice-app`

Actual output:

```text
FOUND  SQL injection on /login
FOUND  XSS on /search
FOUND  Stored XSS on /comments
FOUND  /admin opens without login
FOUND  Debug on or secret in code
FOUND  Security headers missing
FOUND  Plain-text passwords in the database

7 of 7 weak spots found in practice-app/app.py
