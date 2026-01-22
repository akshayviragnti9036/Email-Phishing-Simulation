from flask import Flask, request, render_template_string
import csv
import datetime
import os

app = Flask(__name__)

# File to log clicks
LOG_FILE = "phish_clicks.csv"

# Neutral company-branded landing page
HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Company Security Portal</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f5f7fb;
            margin: 0;
            padding: 0;
            color: #202124;
        }
        .main {
            width: 100vw;
            height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .container {
            background: #fff;
            padding: 40px;
            border-radius: 12px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
            max-width: 600px;
            text-align: center;
        }
        h1 {
            color: #d93025;
            font-size: 26px;
        }
        h2 {
            color: #1a73e8;
        }
        p {
            font-size: 16px;
            line-height: 1.5;
        }
        .highlight {
            background: #e8f0fe;
            padding: 12px;
            border-radius: 8px;
            margin: 20px 0;
            font-weight: bold;
        }
        ul {
            text-align: left;
        }
        footer {
            margin-top: 30px;
            font-size: 12px;
            color: #666;
        }
    </style>
</head>
<body>
    <div class="main">
        <div class="container">
            <h1>⚠ Simulated Phishing Test</h1>
            <p>Hello <strong>{{ email }}</strong>,</p>
            <p>You clicked a link from a <b>simulated phishing email</b>.</p>

            <div class="highlight">
                ✅ This was a <b>training exercise</b>. No data was collected.
            </div>

            <h2>How to Spot Phishing Emails</h2>
            <ul>
                <li>Check the sender’s email address carefully.</li>
                <li>Hover over links before clicking to verify the destination.</li>
                <li>Be cautious of urgent requests for passwords or payments.</li>
                <li>Look for spelling errors or unusual formatting.</li>
                <li>Report suspicious emails to IT/Security immediately.</li>
            </ul>

            <footer>
                Company Security Awareness Program · {{ date }}
            </footer>
        </div>
    </div>
</body>
</html>
"""

def log_click(email, template_id, ip):
    """Log clicks to CSV"""
    header_needed = not os.path.exists(LOG_FILE)
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if header_needed:
            writer.writerow(["timestamp", "email", "template_id", "ip"])
        writer.writerow([
            datetime.datetime.utcnow().isoformat()+"Z",
            email,
            template_id,
            ip
        ])

@app.route("/", methods=["GET"])
def track_click():
    email = request.args.get("r", "unknown")
    template_id = request.args.get("t", "unknown")
    ip = request.remote_addr

    log_click(email, template_id, ip)

    return render_template_string(HTML, email=email, date=datetime.datetime.utcnow().strftime("%Y-%m-%d"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
