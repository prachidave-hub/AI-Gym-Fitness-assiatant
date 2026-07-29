from flask import Flask, render_template, request, redirect, jsonify
from flask_cors import CORS
import sqlite3
from google import genai
import os
import ssl
import subprocess
import sys 
ssl._create_default_https_context = ssl._create_unverified_context

app = Flask(__name__)
CORS(app)
client = genai.Client(api_key="AQ.Ab8RN6JW57X8_pMzHZsWOvx-hJejTZG85rF2ilSPcj6WSXKfeQ")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
     if request.method == "POST":
         email = request.form["email"]
         password = request.form["password"]
         
         conn = sqlite3.connect("gym.db")
         cursor = conn.cursor()

         cursor.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))

         user = cursor.fetchone()

         conn.close()

         if user: 
             return render_template("dashboard.html")
         else:
             return "Invalid Email or Password ❌"
     return render_template("login.html")

@app.route("/dashboard")
def dashboard():

    return render_template("dashboard.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("gym.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(fullname, email, password) VALUES (?, ?, ?)",
            (fullname, email, password)
        )

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")
    
@app.route("/bmi", methods=["GET", "POST"])
def bmi():
    if request.method == "POST":

        height = float(request.form["height"])
        weight = float(request.form["weight"])

        bmi = weight / ((height / 100) ** 2)

        if bmi < 18.5:
            result = "Underweight"

        elif bmi < 25:
            result = "Normal Weight"

        elif bmi < 30:
            result = "Overweight"

        else:
            result = "Obese"

        return render_template(
            "bmi.html",
            bmi=round(bmi, 2),
            result=result
        )

    return render_template("bmi.html")

@app.route("/workout", methods=["GET", "POST"])
def workout():

    if request.method == "POST":

        goal = request.form["goal"]

        if goal == "weight_loss":
            workout = """
🏃 Weight Loss Workout

• Jumping Jacks - 30 reps
• Burpees - 20 reps
• Running - 20 minutes
• Plank - 60 sec
"""

        elif goal == "weight_gain":
            workout = """
💪 Weight Gain Workout

• Push-ups - 20 reps
• Squats - 20 reps
• Dumbbell Press - 15 reps
• Protein Rich Diet
"""

        else:
            workout = """
🔥 Muscle Gain Workout

• Bench Press - 12 reps
• Pull-ups - 15 reps
• Deadlift - 10 reps
• Shoulder Press - 12 reps
"""

        return render_template(
            "workout.html",
            workout=workout
        )

    return render_template("workout.html")

@app.route("/diet", methods=["GET", "POST"])
def diet():

    if request.method == "POST":

        goal = request.form["goal"]

        if goal == "weight_loss":
            diet = """
🥗 Weight Loss Diet

🌅 Breakfast
• Oats
• Apple
• Green Tea

🍛 Lunch
• Brown Rice
• Dal
• Salad

☕ Evening
• Sprouts
• Green Tea

🌙 Dinner
• Vegetable Soup
• Salad

💧 Drink 3 Litres Water
"""

        elif goal == "weight_gain":
            diet = """
🍚 Weight Gain Diet

🌅 Breakfast
• Milk
• Banana
• Peanut Butter

🍛 Lunch
• Rice
• Paneer
• Dal

☕ Evening
• Dry Fruits
• Banana Shake

🌙 Dinner
• Chapati
• Vegetables
• Curd

💧 Drink 4 Litres Water
"""

        else:
            diet = """
💪 Muscle Gain Diet

🌅 Breakfast
• Paneer
• Oats

🍛 Lunch
• Rice
• Paneer
• Dal

☕ Evening
• Protein Shake

🌙 Dinner
• Paneer
• Salad
• Chapati

💧 Drink 4 Litres Water
"""

        return render_template("diet.html", diet=diet)

    return render_template("diet.html")

@app.route("/progress", methods=["GET", "POST"])
def progress():

    conn = sqlite3.connect("gym.db")
    cursor = conn.cursor()

    if request.method == "POST":
        weight = request.form["weight"]

        cursor.execute(
            "INSERT INTO progress(weight) VALUES(?)",
            (weight,)
        )

        conn.commit()

    cursor.execute("SELECT * FROM progress ORDER BY id DESC")
    records = cursor.fetchall()

    conn.close()

    return render_template("progress.html", records=records)

@app.route("/chatbot", methods=["GET", "POST"])
def chatbot():

    answer = ""

    if request.method == "POST":

        question = request.form["question"]

        try:
            response = client.models.generate_content(
                model="gemini-2.5-pro",
                contents=question
            )

            answer = response.text

        except Exception as e:

            return jsonify({
                "success": True,
                "answer": "regular exercise, balanced diet, proper sleep and hydration help improve fitness."
            })

            error = str(e)

            if "429" in error:
                answer = "⚠️ AI ની free limit પૂરી થઈ ગઈ છે. 1 મિનિટ પછી ફરી પ્રયાસ કરો."

            elif "503" in error:
                answer = "⚠️ Gemini AI હાલમાં ખૂબ વ્યસ્ત છે. થોડા સમય પછી ફરી પ્રયાસ કરો."

            else:
                answer = f"Error: {error}"

    return render_template("chatbot.html", answer=answer)

import random

@app.route("/gym_buddy")
def gym_buddy():

    messages = [

        "💪 Keep going! Every workout makes you stronger.",

        "🔥 Don't give up. Consistency is the key to success.",

        "🏆 Great things never come from comfort zones.",

        "💧 Stay hydrated and keep smiling.",

        "😊 Believe in yourself. You can do it!",

        "🚀 Small progress every day leads to big results."

    ]

    message = random.choice(messages)

    return render_template("gym_buddy.html", message=message)

@app.route("/performance")
def performance():

    pushups = 35

    if pushups >= 30:
        score = 100
        level = "🏆 Advanced"

    elif pushups >= 20:
        score = 90
        level = "🔥 Excellent"

    elif pushups >= 15:
        score = 80
        level = "💪 Intermediate"

    elif pushups >= 10:
        score = 70
        level = "👍 Improving"

    else:
        score = 60
        level = "🌱 Beginner"

    return render_template(
        "performance.html",
        pushups=pushups,
        score=score,
        level=level
    )

@app.route("/gym_planner", methods=["GET", "POST"])
def gym_planner():

    plan = ""
    gym = ""

    if request.method == "POST":

        goal = request.form["goal"]

        if goal == "weight_loss":

            plan = """
🏃 Cardio - 30 Minutes
🚴 Cycling - 20 Minutes
🔥 HIIT Workout
"""

            gym = "FitZone Gym"

        elif goal == "weight_gain":

            plan = """
💪 Squats
🏋️ Bench Press
🥛 Protein Diet
"""

            gym = "Power House Gym"

        else:

            plan = """
🏋️ Deadlift
💪 Pull-ups
🏋️ Shoulder Press
🔥 Bench Press
"""

            gym = "Muscle Factory Gym"

    return render_template(
        "gym_planner.html",
        plan=plan,
        gym=gym
    )

@app.route("/habit_tracker", methods=["GET", "POST"])
def habit_tracker():

    message = ""

    if request.method == "POST":

        days = int(request.form["days"])

        if days >= 7:
            message = "🏆 Excellent! You are maintaining a perfect workout habit."

        elif days >= 5:
            message = "💪 Great consistency! Keep going."

        elif days >= 3:
            message = "🙂 Good start. Try to exercise more regularly."

        else:
            message = "🔥 Don't give up! Start with small daily workouts."

    return render_template("habit_tracker.html", message=message)

@app.route("/smart_gym", methods=["GET", "POST"])
def smart_gym():

    advice = ""

    if request.method == "POST":

        heart_rate = int(request.form["heart_rate"])

        if heart_rate > 160:
            advice = "❤️ High Heart Rate! Please take a rest for 5 minutes."

        elif heart_rate >= 120:
            advice = "💪 Perfect! Continue your workout."

        else:
            advice = "🔥 Increase your workout intensity slightly."

    return render_template("smart_gym.html", advice=advice)

@app.route("/logout")
def logout():
    return redirect("/login")

@app.route("/start_ai_trainer")
def start_ai_trainer():
    import os
    import sys

    subprocess.Popen([sys.executable, os.path.join(os.getcwd(), "real_pushup_counter.py")])

    return "Trainer Started"

@app.route("/api/test")
def test():
    return jsonify({"message": "Flask Backend Connected Successfully"})

@app.route("/api/login", methods=['POST'])
def api_login():
    data = request.json

    email = data.get("email")
    password = data.get("password")

    conn = sqlite3.connect("gym.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))  
    user = cursor.fetchone()

    conn.close()

    if user:
        return jsonify({
            "success": True,
            "message": "Login Successful"
        })  
    else:
        return jsonify({
            "success": False,
            "message": "Invalid Email or Password"
        })

@app.route("/api/register", methods=["POST"])
def api_register():

    data = request.json

    fullname = data.get("fullname")
    email = data.get("email")
    password = data.get("password")

    conn = sqlite3.connect("gym.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users(fullname, email, password) VALUES (?, ?, ?)",
        (fullname, email, password)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "message": "Registration Successful"
    })

@app.route("/api/workout", methods=["POST"])
def api_workout():

    data = request.json
    goal = data.get("goal")

    if goal == "weight_loss":
        workout = [
            "30 Min Running",
            "20 Squats",
            "15 push-ups",
            "30 Jumping Jacks"
        ]

    elif goal == "weight_gain":
        workout = [
            "20 Push-ups",
            "15 Pull-ups",
            "20 Bench Press",
            "15 Deadlift"
        ]

    elif goal == "muscle_gain":
        workout =[
            "Chest Workout",
            "Biceps Workout",
            "Shoulder Workout",
            "Leg Workout"
        ]
    

    else:
        workout = [
            "Please Select Goal"
        ]

    return jsonify({
        "success": True,
        "workout": workout
    })

@app.route("/api/diet", methods=["POST"])
def diet_api():
    data = request.get_json()
    goal = data.get("goal")

    diet_plans = {
        "weight_loss": [
            "Breakfast: Oats + Apple",
            "Lunch: Brown Rice + Dal",
            "Dinner: Soup + Salad"
        ],
        "weight_gain": [
            "Breakfast: Milk + Banana",
            "Lunch: Rice + Chicken",
            "Dinner: Paneer + Roti"
        ],
        "muscle_gain": [
            "Breakfast: Eggs + Oats",
            "Lunch: Chicken + Rice",
            "Dinner: Paneer + Vegetables"
        ]
    }

    return jsonify({
        "success": True,
        "diet": diet_plans.get(goal, [])
    })

@app.route("/api/bmi", methods=["POST"])
def api_bmi():
    data = request.json

    height = float(data.get("height"))
    weight = float(data.get("weight"))

    bmi = weight / ((height / 100) ** 2)

    if bmi < 18.5:
        result = "Underweight"
    elif bmi < 25:
        result = "Normal Weight"
    elif bmi < 30:
        result = "Overweight"
    else:
        result = "Obese"

    return jsonify({
        "success": True,
        "bmi": round(bmi, 2),
        "result": result
    })

@app.route("/api/progress", methods=["POST"])
def api_progress():

    data = request.json
    weight = data.get("weight")

    conn = sqlite3.connect("gym.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO progress(weight) VALUES(?)",
        (weight,)
    )

    conn.commit()

    cursor.execute("SELECT weight FROM progress ORDER BY id DESC")
    rows = cursor.fetchall()

    conn.close()

    records = [str(row[0]) + " kg" for row in rows]

    return jsonify({
        "success": True,
        "records": records
    })

@app.route("/api/chatbot", methods=["POST"])
def api_chatbot():

    data = request.json
    question = data.get("question", "").lower()

    if "lose weight" in question:
        answer = "Exercise 30-45 minutes daily and eat a calorie-deficit diet."

    elif "gain weight" in question:
        answer = "Eat protein-rich foods and do strength training."

    elif "protein" in question:
        answer = "Eggs, milk, paneer, chicken, fish and soy are excellent protein sources."

    else:
        answer = "Stay active, eat healthy food, drink enough water and sleep 7-8 hours every day."

    return jsonify({
        "success": True,
        "answer": answer
    })

@app.route("/api/start-pushup")
def start_pushup():
 try:
    import subprocess

    subprocess.Popen(["python", "pushup_counter.py"])

    return jsonify({
        "success": True,
        "message": "AI Trainer Started Successfully"
    })
 except Exception as e:
    return jsonify({
        "success": False,
        "message": str(e)
    })


if __name__ == "__main__":
    app.run(debug=True)