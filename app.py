from flask import Flask, render_template
import socket

app = Flask(__name__)

targets = [
    "scanme.nmap.org",
    "localhost"
]

ports = [22, 80, 443]

def scan_host(host):
    findings = []

    for port in ports:
        sock = socket.socket()
        sock.settimeout(1)

        result = sock.connect_ex((host, port))

        if result == 0:
            findings.append(port)

        sock.close()

    return findings

@app.route("/")

def dashboard():

    report = {}

    for host in targets:
        report[host] = scan_host(host)

    return render_template(
        "index.html",
        report=report
    )

if __name__ == "__main__":
    app.run(debug=True)