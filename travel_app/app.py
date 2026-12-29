import json
from pathlib import Path

from flask import Flask, render_template, request

app = Flask(__name__)

DATA_DIR = Path(__file__).parent / "data"


def load_data(name):
    return json.loads((DATA_DIR / f"{name}.json").read_text(encoding="utf-8"))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/tours")
def tours():
    return render_template("tours.html", activities=load_data("activities"))


@app.route("/booking", methods=["GET", "POST"])
def booking():
    activities = load_data("activities")
    data = request.form if request.method == "POST" else request.args
    form = {
        "name": data.get("name", "").strip(),
        "email": data.get("email", "").strip(),
        "activity": data.get("activity", ""),
        "people": data.get("people", "1"),
    }
    error = None
    success = None

    if request.method == "POST":
        activity = next(
            (a for a in activities if str(a["id"]) == form["activity"]), None
        )

        if not form["name"] or not form["email"]:
            error = "Вкажіть ім'я та email."
        elif "@" not in form["email"]:
            error = "Вкажіть коректний email."
        elif activity is None:
            error = "Оберіть тур зі списку."
        elif not form["people"].isdecimal() or int(form["people"]) < 1:
            error = "Кількість людей має бути цілим числом від 1."
        else:
            success = (
                f"Дякуємо, {form['name']}! Заявку на «{activity['title']}» "
                f"прийнято. Ми напишемо на {form['email']}."
            )

    return render_template(
        "booking.html",
        activities=activities,
        form=form,
        error=error,
        success=success,
    )


@app.route("/faq")
def faq():
    return render_template("faq.html", faq=load_data("faq"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
