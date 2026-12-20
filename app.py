from flask import Flask, request, redirect, url_for, session, render_template_string
import secrets
import random
import os

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", secrets.token_hex(32))

# Demo credentials from the original console program.
# Change these before using the app for anything beyond practice.
STORED_USERNAME = "admin"
STORED_PASSWORD = "durgeshwari1234"

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Two-Factor Authentication Demo</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0; min-height: 100vh; display: grid; place-items: center;
      padding: 24px; font-family: Arial, sans-serif; color: #eaf0ff;
      background: radial-gradient(circle at top left, #263b70, #101629 55%, #090d18);
    }
    .card {
      width: min(100%, 420px); padding: 34px; border-radius: 22px;
      background: rgba(20, 29, 52, .94); border: 1px solid #35466d;
      box-shadow: 0 22px 70px rgba(0,0,0,.35);
    }
    .tag { color: #8fb4ff; font-size: 12px; letter-spacing: 2px; font-weight: bold; }
    h1 { margin: 12px 0 8px; font-size: 27px; }
    .sub { color: #aab7d2; line-height: 1.5; margin: 0 0 24px; }
    label { display: block; margin: 16px 0 7px; color: #cbd6ed; font-size: 14px; }
    input {
      width: 100%; padding: 13px 14px; border-radius: 10px;
      border: 1px solid #435579; background: #101a30; color: white; font-size: 15px;
      outline: none;
    }
    input:focus { border-color: #7aa7ff; box-shadow: 0 0 0 3px #4b83e522; }
    button {
      width: 100%; margin-top: 22px; padding: 13px; border: 0; border-radius: 10px;
      background: linear-gradient(90deg, #4d83f5, #7668ed); color: white;
      font-size: 15px; font-weight: bold; cursor: pointer;
    }
    button:hover { filter: brightness(1.1); }
    .message { padding: 12px 14px; border-radius: 10px; margin: 16px 0; line-height: 1.4; }
    .error { background: #51252d; color: #ffc5cb; }
    .success { background: #173e38; color: #aaf2d7; }
    .otp { margin-top: 16px; padding: 16px; text-align: center; border-radius: 12px;
      background: #0d1930; border: 1px dashed #6d8ed0; }
    .otp strong { display: block; font-size: 32px; letter-spacing: 8px; color: #9fc0ff; margin-top: 8px; }
    .hint { color: #8798b8; font-size: 12px; margin-top: 22px; line-height: 1.5; }
    a { color: #9fc0ff; text-decoration: none; }
  </style>
</head>
<body>
  <main class="card">
    <div class="tag">SECURITY DEMO</div>
    <h1>Two-Factor Login</h1>
    <p class="sub">Sign in with your username and password, then verify the one-time password.</p>
    {% if message %}<div class="message {{ kind }}">{{ message }}</div>{% endif %}
    {% if stage == "login" %}
      <form method="post" action="{{ url_for('login') }}">
        <label for="username">Username</label>
        <input id="username" name="username" autocomplete="username" required>
        <label for="password">Password</label>
        <input id="password" name="password" type="password" autocomplete="current-password" required>
        <button type="submit">Verify credentials</button>
      </form>
    {% elif stage == "otp" %}
      <div class="otp">Your demo OTP is<strong>{{ otp }}</strong></div>
      <form method="post" action="{{ url_for('verify') }}">
        <label for="otp">Enter the 4-digit OTP</label>
        <input id="otp" name="otp" inputmode="numeric" pattern="[0-9]{4}" maxlength="4" required autofocus>
        <button type="submit">Verify OTP</button>
      </form>
      <p class="hint">For this local demonstration, the OTP is displayed on this page instead of being sent by SMS or email.</p>
    {% elif stage == "success" %}
      <div class="message success">Login successful! Access granted.</div>
      <a href="{{ url_for('logout') }}">Log out</a>
    {% endif %}
    <p class="hint">Practice project only — do not use these demo credentials or this OTP flow to protect real accounts.</p>
  </main>
</body>
</html>
"""

def page(stage, message="", kind="", otp=None):
    return render_template_string(PAGE, stage=stage, message=message, kind=kind, otp=otp)

@app.get("/")
def home():
    if session.get("authenticated"):
        return page("success")
    if session.get("pending_otp"):
        return page("otp", otp=session["pending_otp"])
    return page("login")

@app.post("/login")
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    if username == STORED_USERNAME and password == STORED_PASSWORD:
        otp = f"{random.randint(0, 9999):04d}"
        session["pending_otp"] = otp
        session.pop("authenticated", None)
        return page("otp", "Password correct. Complete OTP verification.", "success", otp)
    return page("login", "Invalid username or password.", "error"), 401

@app.post("/verify")
def verify():
    entered = request.form.get("otp", "")
    expected = session.get("pending_otp")
    if expected and secrets.compare_digest(entered, expected):
        session.pop("pending_otp", None)
        session["authenticated"] = True
        return page("success", "Login successful! Access granted.", "success")
    return page("otp", "Wrong OTP. Access denied. Try again.", "error",
                session.get("pending_otp")), 401

@app.get("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    print("\\nTwo-Factor Authentication Demo")
    print("Open http://127.0.0.1:5000 in your browser")
    print("Demo username: admin")
    print("Demo password: durgeshwari1234\\n")
    app.run(host="127.0.0.1", port=5000, debug=True)
