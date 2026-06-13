from flask import Flask, render_template, request

# -*- coding: utf-8 -*-
from openrouter_api import improve_text

app = Flask(__name__)  # ← вот эта строка обязательна

# Пустой словарь для растений
plants = {
    "hvoynye": {
        "title": "Хвойные растения",
        "description": "Вечнозелёные растения, сохраняющие декоративность круглый год. Подходят для живых изгородей и ландшафтного дизайна.",
        "image": "images/hvoynye.jpg",
        "items": [
            {
                "name": "Ель голубая (Picea pungens Glauca)",
                "price": 950,
                "discount": 10,
                "final_price": 855,
                "description": "Декоративная голубая ель с плотной симметричной кроной. Устойчива к морозам и засухе.",
                "image": "images/el_golubaya.jpg"
            },
            {
                "name": "Туя западная Смарагд",
                "price": 350,
                "discount": 5,
                "final_price": 332,
                "description": "Популярный сорт туи с ярко‑зелёной хвоей. Идеальна для живых изгородей.",
                "image": "images/tuya_smaragd.jpg"
            },
            {
                "name": "Можжевельник Blue Chip",
                "price": 280,
                "discount": 0,
                "final_price": 280,
                "description": "Почвопокровный сорт с серебристо‑голубой хвоей. Быстро разрастается.",
                "image": "images/mozhzhevelnik_bluechip.jpg"
            }
        ]
    },

    "cvetushchie": {
        "title": "Цветущие растения",
        "description": "Яркие декоративные растения, которые украсят сад в течение всего сезона.",
        "image": "images/cvetushchie.jpg",
        "items": [
            {
                "name": "Гортензия метельчатая Limelight",
                "price": 420,
                "discount": 15,
                "final_price": 357,
                "description": "Крупные лаймовые соцветия, которые к осени становятся розовыми. Цветёт обильно и долго.",
                "image": "images/gortenziya_limelight.jpg"
            },
            {
                "name": "Роза Red Naomi",
                "price": 180,
                "discount": 0,
                "final_price": 180,
                "description": "Классическая красная роза с крупными бархатными бутонами и насыщенным ароматом.",
                "image": "images/roza_rednaomi.jpg"
            },
            {
                "name": "Лаванда узколистная",
                "price": 150,
                "discount": 10,
                "final_price": 135,
                "description": "Ароматное растение, цветущее всё лето. Привлекает пчёл и бабочек, подходит для бордюров.",
                "image": "images/lavanda.jpg"
            }
        ]
    },

    "ekzoticheskie": {
        "title": "Экзотические растения",
        "description": "Редкие и необычные растения, которые станут акцентом любого сада.",
        "image": "images/ekzoticheskie.jpg",
        "items": [
            {
                "name": "Трахикарпус Форчуна",
                "price": 1200,
                "discount": 20,
                "final_price": 960,
                "description": "Зимостойкая пальма, выдерживающая морозы до –15°C. Подходит для выращивания в саду и в кадках.",
                "image": "images/trahikarpus.jpg"
            },
            {
                "name": "Бамбук Фаргезия",
                "price": 650,
                "discount": 0,
                "final_price": 650,
                "description": "Неагрессивный бамбук, который не расползается. Идеален для живых стен и декоративных групп.",
                "image": "images/bambuk_fargeziya.jpg"
            },
            {
                "name": "Олива европейская",
                "price": 900,
                "discount": 10,
                "final_price": 810,
                "description": "Средиземноморское дерево, которое можно выращивать в кадке. Любит солнце и лёгкие почвы.",
                "image": "images/oliva.jpg"
            }
        ]
    }
}



# Маршрут для главной страницы
@app.route("/")
def landing():
    return render_template("landing.html")

# Маршрут для тестовой страницы
@app.route("/start")
def start():
    return render_template("start.html")


# Маршрут для страницы категории
@app.route("/plant/<category>")
def plant(category):
    data = plants[category]
    if category == "hvoynye":
        template = "hvoynye.html"
    elif category == "cvetushchie":
        template = "cvetushchie.html"
    elif category == "ekzoticheskie":
        template = "ekzoticheskie.html"
    else:
        template = "plant.html"
    return render_template(template, category=category, data=data)


# Маршрут для страницы товара
@app.route("/plant/<category>/<plant_name>")
def plant_detail(category, plant_name):
    plant = next((p for p in plants[category]['items'] if p['name'] == plant_name), None)
    category_title = plants[category]['title']
    return render_template("plant_detail.html", plant=plant, category=category, category_title=category_title)


# Маршрут для генератора постов
@app.route("/generate_post/<category>/<plant_name>")
def generate_post(category, plant_name):
    plant = next((p for p in plants[category]['items'] if p['name'] == plant_name), None)
    category_title = plants[category]['title']
    return render_template("generate_post.html", plant=plant, category=category, category_title=category_title)


# Маршрут для генерации поста через Nex AGI
@app.route("/generate", methods=["POST"])
def generate():
    raw_text = request.form["text"]
    prompt = f"""
Ты опытный маркетолог садового центра.

На основе описания растения создай продающий пост для ВКонтакте.

Структура:
1. Яркий заголовок.
2. 2-3 абзаца с преимуществами растения.
3. Для чего оно подходит в саду.
4. Призыв заказать.

Описание растения:

{raw_text}
"""
    improved = improve_text(prompt)
    plant_name = request.form.get("plant_name")
    category = request.form.get("category")
    plant = next((p for p in plants[category]['items'] if p['name'] == plant_name), None)
    category_title = plants[category]['title']
    return render_template(
        "generate_post.html",
        plant=plant,
        category=category,
        category_title=category_title,
        improved_text=improved
    )

@app.route("/test_ai")
def test_ai():
    from openrouter_api import improve_text
    test_prompt = "Напиши короткий тестовый текст о пользе комнатных растений."
    result = improve_text(test_prompt)
    return f"<h2>Ответ модели:</h2><p>{result}</p>"


# Запуск сервера с режимом отладки
if __name__ == "__main__":
    print(app.url_map)
    app.run(debug=True)



