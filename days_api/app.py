"""This file defines the API routes."""

# pylint: disable = no-name-in-module

from datetime import datetime, date

from flask import Flask, Response, request, jsonify

from date_functions import (convert_to_datetime, get_day_of_week_on,
                            get_days_between, get_current_age)

app_history = []

app = Flask(__name__)


def add_to_history(current_request):
    """Adds a route to the app history."""
    app_history.append({
        "method": current_request.method,
        "at": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "route": current_request.endpoint
    })

def clear_history():
    """Clears the app history."""
    app_history.clear()


@app.get("/")
def index():
    """Returns an API welcome messsage."""
    add_to_history(request)
    return jsonify({"message": "Welcome to the Days API."})

@app.route("/between", methods=["POST"])
def get_number_of_days():
    add_to_history(request)
    dates = request.json

    if "first" not in dates or "last" not in dates:
        return {"error": "Missing required data."}, 400

    try:
        first = convert_to_datetime(dates["first"])
        last = convert_to_datetime(dates["last"])
    except (ValueError,TypeError):
        return {"error": "Unable to convert value to datetime."},400

    days = get_days_between(first,last)

    return {"days":days},200

@app.route("/weekday", methods=["POST"])
def get_weekday():
    add_to_history(request)
    dates = request.json

    if "date" not in dates:
        return {"error": "Missing required data."}, 400

    try:
        date = convert_to_datetime(dates["date"])
        weekday = get_day_of_week_on(date)
    except (ValueError,TypeError):
        return {"error": "Unable to convert value to datetime."},400
    return {"weekday": weekday}

@app.route("/history", methods=["GET","DELETE"])
def get_history_api_request():
    if request.method == "GET":
        add_to_history(request)
        args = request.args
        number = args.get("number",5)

        try:
            number = int(number)
        except ValueError:
            return {"error": "Number must be an integer between 1 and 20."}, 400

        if number < 1 or number > 20:
            return {"error": "Number must be an integer between 1 and 20."}, 400

        return app_history[:number],200

    if request.method == "DELETE":
        add_to_history(request)
        app_history.clear()
        return { "status": "History cleared" }
    
@app.route("/current_age", methods=["GET"])
def get_age():
    add_to_history(request)
    args = request.args
    birthday_string = args.get("date")

    if not birthday_string:
        return {"error": "Missing required data"}, 400
    
    try:
        birthday = datetime.strptime(birthday_string, "%Y-%m-%d").date()
        age = get_current_age(birthday)
    except (ValueError,TypeError) as e:
        return {"error": str(e)},400
    
    return {"current_age": age},200



if __name__ == "__main__":
    app.config['TESTING'] = True
    app.config['DEBUG'] = True
    app.run(port=8080, debug=True)
