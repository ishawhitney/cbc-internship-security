# Threat model

| Entry point | Methods | Main risk |
|---|---|---|
| / | GET | missing headers, debug mode; error messages may reveal internal details |
| /admin | GET | anyone can open it; unauthorized users may modify sensitive data |
| /comments | GET,POST | stored XSS in comments; users may post spam or harmful links |
| /login | GET,POST | SQL injection, guessing passwords; no rate limit may allow repeated attempts |
| /search | GET | XSS in search text; search terms may expose private information in URLs |

## Security findings and severity

| Security issue | Severity |
|---|---|
| SQL Injection on /login | High |
| Reflected XSS on /search | Medium |
| Stored XSS on /comments | High |
| Unprotected /admin page | High |
| Debug mode or exposed secret | High |
| Missing security headers | Medium |
| Plain-text passwords in database | High |
