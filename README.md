# Love Surprise — Flask website

A beginner-friendly romantic quiz website built with Python + Flask.

## Files
- `app.py` — Python / Flask application and input validation
- `templates/index.html` — website structure and quiz
- `static/style.css` — responsive romantic styling
- `requirements.txt` — packages needed for hosting

## Run locally (optional)
1. Install Python.
2. In this folder, run: `pip install -r requirements.txt`
3. Run: `python app.py`
4. Open `http://127.0.0.1:5000` in your browser.

## Deploy to Render
1. Upload these project files to a GitHub repository.
2. In Render, choose **New → Web Service** and connect that repository.
3. Set Language to **Python 3**.
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`
6. Choose a plan and deploy. Render will provide a public `onrender.com` URL.

Note: Render free web services can sleep after inactivity, so the first visit after a quiet period may take a little longer.
The app does not save submitted answers; it only uses them to create the result page for that request.
