from flask import Flask, render_template

app = Flask(__name__)

subsystems = [
    {"name": "Система жизнеобеспечения", "status": "ok",       "value": 42,  "unit": "%"},
    {"name": "Двигатели",                "status": "warning",  "value": 67,  "unit": "°C"},
    {"name": "Терморегуляция",           "status": "critical", "value": 95,  "unit": "°C"},
    {"name": "Солнечные панели",         "status": "ok",       "value": 88,  "unit": "%"},
    {"name": "Связь",                    "status": "warning",  "value": 12,  "unit": "dBm"},
]

battery = 17

@app.route("/")
def index():
    return render_template(
        "index.html",
        subsystems=subsystems,
        battery=battery,
    )

if __name__ == "__main__":
    app.run(debug=True)