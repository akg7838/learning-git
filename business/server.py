from flask import Flask, render_template, request, jsonify
from weather import get_weather
from waitress import serve  

app = Flask(__name__, template_folder="../templates", static_folder="../static")
@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html")    
    # return "Rendering index.html"

@app.route("/weather", methods=["GET", "POST"])
def weather_view():
    if request.method == "POST":
        city = request.form.get("city")
        weather_data = get_weather(city)
        title = city
        if weather_data:
            main = weather_data.get("main", {})
            weather = weather_data.get("weather", [{}])[0]
            temp = main.get("temp")
            feels_like = main.get("feels_like")
            description = weather.get("description")
            status = f"{description}"
            return render_template("weather.html", title=city, status=status, temp=temp, feels_like=feels_like)
        else:
            return render_template("city-not-found.html")  
if __name__ == "__main__":
    serve(app, host='0.0.0.0', port=8000)
