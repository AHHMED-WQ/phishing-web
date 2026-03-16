from flask import Flask, render_template, request
import re

app = Flask(__name__)

def check_url(url):
    score = 0
    if not url.startswith("https"):
        score += 1
    if len(url) > 75:
        score += 1
    ip_pattern = r"https?://\d+\.\d+\.\d+\.\d+"
    if re.search(ip_pattern, url):
        score += 2
    suspicious = ["login","verify","account","bank","update","free"]
    for word in suspicious:
        if word in url.lower():
            score += 1
    if score >= 4:
        return "❌ High Risk Phishing Site"
    elif score >= 2:
        return "⚠ Suspicious Website"
    else:
        return "✅ Safe Website"

@app.route("/", methods=["GET","POST"])
def home():
    result = ""
    if request.method == "POST":
        url = request.form["url"]
        result = check_url(url)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)