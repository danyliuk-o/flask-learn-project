# flask-learn-project

ТурЛенд - навчальний застосунок на Flask для перегляду та бронювання екскурсій і майстер-класів.

## Запуск

Потрібен Python 3.9 або новіший.

```bash
git clone https://github.com/danyliuk-o/flask-learn-project.git
cd flask-learn-project
python3 -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python travel_app/app.py
```

Застосунок відкриється за адресою http://127.0.0.1:5001

## Маршрути

| Маршрут | Сторінка |
|---|---|
| `/` | Головна |
| `/tours` | Список екскурсій і майстер-класів |
| `/booking` | Форма бронювання |
| `/faq` | Часті запитання |

Тури зберігаються у списку `ACTIVITIES` в `travel_app/app.py`. Бази даних немає, тому заявки не зберігаються.
