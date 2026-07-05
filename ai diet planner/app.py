from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    name = request.form["name"]
    age = request.form["age"]
    weight = request.form["weight"]
    height = request.form["height"]
    goal = request.form["goal"]
    food = request.form["food"]

    if goal == "Weight Loss":

        result = f"""
🥗 Personalized Diet Plan

Name : {name}
Age : {age}
Weight : {weight} kg
Height : {height} cm
Food Preference : {food}

🌞 Breakfast
• Oats
• Boiled Egg / Sprouts
• Apple

🍛 Lunch
• Brown Rice
• Dal
• Mixed Vegetables
• Salad

🥜 Evening Snack
• Handful of Nuts
• Green Tea

🌙 Dinner
• Chapati
• Vegetable Curry
• Paneer / Chicken

💧 Water Intake
3 Litres per day

🏃 Exercise
45 Minutes Walking

🔥 Calories
1800 kcal/day
"""

    elif goal == "Weight Gain":

        result = f"""
🥗 Personalized Diet Plan

Name : {name}

🌞 Breakfast
• Milk
• Banana
• Peanut Butter Toast

🍛 Lunch
• Rice
• Chicken / Paneer
• Vegetables

🥜 Evening Snack
• Dry Fruits
• Fruit Juice

🌙 Dinner
• Chapati
• Egg Curry
• Rice

💧 Water Intake
3.5 Litres

🏋 Exercise
Strength Training

🔥 Calories
2600 kcal/day
"""

    else:

        result = f"""
🥗 Personalized Diet Plan

Name : {name}

🌞 Breakfast
• Idli
• Sambar

🍛 Lunch
• Rice
• Dal
• Vegetables

🥜 Evening Snack
• Fruits

🌙 Dinner
• Chapati
• Vegetable Curry

💧 Water Intake
2.5 Litres

🚶 Exercise
30 Minutes Walking

🔥 Calories
2200 kcal/day
"""

    return render_template("result.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)