from flask import Flask, render_template, jsonify, request
from data_provider import get_system_data

app = Flask(__name__)

# Dashboard running state
running = True


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/data")
def data():
    global running
    if running:
        return jsonify(get_system_data())
    else:
        return jsonify({"status": "stopped"})


@app.route("/toggle", methods=["POST"])
def toggle():
    global running
    running = not running
    return jsonify({"running": running})


if __name__ == "__main__":
    app.run(debug=True)