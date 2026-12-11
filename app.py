from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    answers = None
    error = None

    if request.method == "POST":
        nickname = request.form.get("nickname", "").strip()
        word = request.form.get("word", "").strip()
        message = request.form.get("message", "").strip()

        try:
            love = int(request.form.get("love", ""))
            rating = int(request.form.get("rating", ""))
            if not 1 <= love <= 100:
                raise ValueError
            if not 1 <= rating <= 10:
                raise ValueError
        except ValueError:
            error = "Please enter a love score from 1–100 and a rating from 1–10."
        else:
            answers = {
                "nickname": nickname or "my favourite person",
                "word": word or "Amazing",
                "love": love,
                "message": message or "You make my days brighter.",
                "rating": rating,
            }

    return render_template("index.html", answers=answers, error=error)


if __name__ == "__main__":
    app.run(debug=True)
