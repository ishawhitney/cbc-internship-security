# Scans ONLY your own machine (127.0.0.1).
import socket
import threading
import http.server
import time

# Start a small web server on port 8000
srv = http.server.HTTPServer(
    ("127.0.0.1", 8000),
    http.server.SimpleHTTPRequestHandler
)

threading.Thread(target=srv.serve_forever, daemon=True).start()
time.sleep(0.3)

COMMON = {
    21: "ftp",
    22: "ssh",
    25: "smtp",
    80: "http",
    443: "https",
    3306: "mysql",
    5432: "postgres",
    8000: "http-alt",
    8080: "http-proxy"
}

open_ports = []

for port, name in COMMON.items():
    s = socket.socket()
    s.settimeout(0.3)

    if s.connect_ex(("127.0.0.1", port)) == 0:
        open_ports.append(port)

    s.close()

print("Checked", len(COMMON), "common ports on 127.0.0.1")

for p in open_ports:
    print(f"OPEN  {p:5} {COMMON[p]}")

print("8000 is open because this script started a web server there.")

srv.shutdown()
