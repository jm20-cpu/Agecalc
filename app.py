from flask import Flask, render_template, request
from datetime import datetime
from dateutil.relativedelta import relativedelta

app = Flask(__name__)

zodiac_traits = {

    "Aries": "Confident, brave and energetic.",
    "Taurus": "Reliable, patient and practical.",
    "Gemini": "Smart, curious and friendly.",
    "Cancer": "Loyal, emotional and caring.",
    "Leo": "Creative, passionate and cheerful.",
    "Virgo": "Kind, analytical and hardworking.",
    "Libra": "Balanced, peaceful and social.",
    "Scorpio": "Determined, brave and mysterious.",
    "Sagittarius": "Optimistic, adventurous and honest.",
    "Capricorn": "Disciplined, wise and responsible.",
    "Aquarius": "Independent, original and intelligent.",
    "Pisces": "Gentle, artistic and compassionate."

}

def zodiac(day, month):

    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Aries"

    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Taurus"

    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Gemini"

    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Cancer"

    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Leo"

    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Virgo"

    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Libra"

    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Scorpio"

    elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
        return "Sagittarius"

    elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn"

    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Aquarius"

    else:
        return "Pisces"

@app.route("/", methods=["GET", "POST"])

def home():

    result = None

    if request.method == "POST":

        dob = request.form["dob"]

        birth = datetime.strptime(dob, "%Y-%m-%d")

        now = datetime.now()

        age = relativedelta(now, birth)

        total_seconds = int((now - birth).total_seconds())

        total_minutes = total_seconds // 60

        total_hours = total_minutes // 60

        total_days = (now - birth).days

        total_weeks = total_days // 7

        sign = zodiac(birth.day, birth.month)

        result = {

            "years": age.years,
            "months": age.months,
            "weeks": total_weeks,
            "days": total_days,
            "hours": total_hours,
            "minutes": total_minutes,
            "seconds": total_seconds,
            "sign": sign,
            "traits": zodiac_traits.get(sign, "Unknown")

        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
