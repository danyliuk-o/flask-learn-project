from flask import Flask, render_template, request

app = Flask(__name__)

# Бази даних поки немає, тому активності зберігаються у звичайному списку
ACTIVITIES = [
    {
        "id": 1,
        "type": "Екскурсія",
        "title": "Прогулянка Старим містом",
        "city": "Львів",
        "date": "16.01.2027",
        "description": "Пішохідний маршрут історичним центром із гідом.",
        "duration": "2 години",
        "price": 350,
    },
    {
        "id": 2,
        "type": "Екскурсія",
        "title": "Замки Львівщини",
        "city": "Львів",
        "date": "23.01.2027",
        "description": "Автобусна поїздка до Олеського та Золочівського замків.",
        "duration": "1 день",
        "price": 1200,
    },
    {
        "id": 3,
        "type": "Майстер-клас",
        "title": "Гончарство для початківців",
        "city": "Київ",
        "date": "30.01.2027",
        "description": "Створіть власну чашку на гончарному крузі.",
        "duration": "1,5 години",
        "price": 500,
    },
    {
        "id": 4,
        "type": "Майстер-клас",
        "title": "Випікання пряників",
        "city": "Івано-Франківськ",
        "date": "06.02.2027",
        "description": "Замішуємо тісто, випікаємо та розписуємо пряники.",
        "duration": "2 години",
        "price": 400,
    },
    {
        "id": 5,
        "type": "Екскурсія",
        "title": "Одеса: від Дерибасівської до моря",
        "city": "Одеса",
        "date": "13.02.2027",
        "description": "Прогулянка центром повз Оперний театр до Приморського бульвару.",
        "duration": "3 години",
        "price": 450,
    },
]

FAQ = [
    {
        "question": "Як забронювати тур?",
        "answer": "Оберіть тур у списку, натисніть «Забронювати» та заповніть форму.",
    },
    {
        "question": "Чи можна записати кількох людей однією заявкою?",
        "answer": "Так, вкажіть потрібну кількість людей у формі бронювання.",
    },
    {
        "question": "Де подивитися дату та ціну?",
        "answer": "Місто, дата, тривалість і ціна вказані в картці кожного туру.",
    },
    {
        "question": "Чи потрібно платити під час бронювання?",
        "answer": "Ні, на сайті ви лише залишаєте заявку.",
    },
]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/tours")
def tours():
    return render_template("tours.html", activities=ACTIVITIES)


@app.route("/booking", methods=["GET", "POST"])
def booking():
    # Під час GET значення беруться з адреси (?activity=2), під час POST - з форми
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
            (a for a in ACTIVITIES if str(a["id"]) == form["activity"]), None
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
        activities=ACTIVITIES,
        form=form,
        error=error,
        success=success,
    )


@app.route("/faq")
def faq():
    return render_template("faq.html", faq=FAQ)


if __name__ == "__main__":
    # Порт 5000 на macOS зайнятий службою AirPlay
    app.run(debug=True, port=5001)
