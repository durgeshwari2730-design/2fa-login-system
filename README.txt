# Two-Factor Authentication Demo (Localhost)

## Run on Windows

1. Extract this ZIP file.
2. Open PowerShell or Command Prompt in the extracted folder.
3. (Optional but recommended) Create a virtual environment:

   `py -m venv .venv`

4. Activate it:

   PowerShell: `.\.venv\Scripts\Activate.ps1`

   Command Prompt: `.venv\Scripts\activate.bat`

5. Install Flask:

   `py -m pip install -r requirements.txt`

6. Start the website:

   `py app.py`

7. Open this address in your browser:

   `http://127.0.0.1:5000`

## Demo login

- Username: `admin`
- Password: `durgeshwari1234`

After the password is accepted, the demo OTP appears on the page. Enter it to complete login.

This is an educational localhost demo, not production-grade authentication. The OTP is displayed in the browser rather than sent to a verified phone or email.
